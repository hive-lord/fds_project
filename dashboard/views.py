import base64
import io
import json

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from django.contrib import messages
from django.db import transaction
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ImportForm, RecordForm
from .models import StudentRecord

FIELDS = ['student_id', 'name', 'subject', 'study_hours', 'score', 'recorded_on']


def index(request):
    records = StudentRecord.objects.all()
    rows = list(records.values(*FIELDS))
    stats, chart = None, None
    if rows:
        df = pd.DataFrame(rows)
        scores = df['score'].to_numpy(dtype=float)
        stats = {'count': len(df), 'mean': np.mean(scores), 'median': np.median(scores),
                 'by_subject': df.groupby('subject')['score'].mean().round(2).to_dict()}
        fig, ax = plt.subplots(figsize=(7, 3.5))
        sns.scatterplot(data=df, x='study_hours', y='score', hue='subject', ax=ax, palette='Set2', s=75, edgecolor='white', linewidth=0.8)
        ax.set(xlabel='Study hours per week', ylabel='Score', ylim=(0, 105))
        ax.grid(axis='y', color='#e8ede8', linewidth=0.8)
        ax.set_axisbelow(True)
        sns.despine(ax=ax)
        fig.tight_layout()
        buffer = io.BytesIO()
        fig.savefig(buffer, format='png', dpi=120)
        plt.close(fig)
        chart = base64.b64encode(buffer.getvalue()).decode('ascii')
    return render(request, 'dashboard/index.html', {'records': records, 'stats': stats, 'chart': chart, 'import_form': ImportForm()})


def record_form(request, pk=None):
    record = get_object_or_404(StudentRecord, pk=pk) if pk else None
    form = RecordForm(request.POST or None, instance=record)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('index')
    return render(request, 'dashboard/form.html', {'form': form, 'record': record})


@require_POST
def delete_record(request, pk):
    get_object_or_404(StudentRecord, pk=pk).delete()
    return redirect('index')


def export_json(request):
    rows = list(StudentRecord.objects.values(*FIELDS))
    response = JsonResponse(rows, safe=False, json_dumps_params={'indent': 2})
    response['Content-Disposition'] = 'attachment; filename="student-records.json"'
    return response


@require_POST
def import_json(request):
    form = ImportForm(request.POST, request.FILES)
    try:
        if not form.is_valid():
            raise ValueError('Choose a JSON file.')
        upload = form.cleaned_data['file']
        if upload.size > 1024 * 1024:
            raise ValueError('File exceeds the 1 MB limit.')
        rows = json.loads(upload.read().decode('utf-8'))
        if not isinstance(rows, list) or not rows:
            raise ValueError('Expected a non-empty JSON array of records.')
        with transaction.atomic():
            for number, row in enumerate(rows, 1):
                if not isinstance(row, dict) or set(row) != set(FIELDS):
                    raise ValueError(f'Row {number}: expected exactly these fields: {", ".join(FIELDS)}.')
                record_form = RecordForm(row)
                if not record_form.is_valid():
                    raise ValueError(f'Row {number}: {record_form.errors.as_text()}')
                record_form.save()
    except (ValueError, UnicodeDecodeError) as exc:
        messages.error(request, f'Import failed: {exc}')
    else:
        messages.success(request, f'Imported {len(rows)} records.')
    return redirect('index')
