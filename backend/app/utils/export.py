"""
数据导出工具
"""
from flask import Response
import csv
import io
from openpyxl import Workbook
from openpyxl.writer.excel import save_virtual_workbook


def export_to_csv(data, filename):
    """导出为CSV"""
    if not data:
        return Response('', mimetype='text/csv')
    
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)
    
    response = Response(
        output.getvalue(),
        mimetype='text/csv',
        headers={'Content-Disposition': f'attachment; filename={filename}.csv'}
    )
    return response


def export_to_excel(data, filename):
    """导出为Excel"""
    if not data:
        return Response('', mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    
    wb = Workbook()
    ws = wb.active
    
    if data:
        # 写入表头
        headers = list(data[0].keys())
        ws.append(headers)
        
        # 写入数据
        for row in data:
            values = [str(v) if v is not None else '' for v in row.values()]
            ws.append(values)
    
    output = io.BytesIO()
    wb.save(output)
    output.seek(0)
    
    response = Response(
        output.read(),
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        headers={'Content-Disposition': f'attachment; filename={filename}.xlsx'}
    )
    return response

