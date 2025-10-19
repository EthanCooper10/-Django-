from django.http import HttpResponse
import pandas as pd

def export_to_csv(data, filename):
    """
    Export the given data to a CSV file.
    
    Parameters:
    - data: A pandas DataFrame containing the data to export.
    - filename: The name of the file to save the data to.
    
    Returns:
    - HttpResponse: A response object with the CSV file.
    """
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="{filename}.csv"'
    
    data.to_csv(path_or_buf=response, index=False)
    
    return response

def export_to_excel(data, filename):
    """
    Export the given data to an Excel file.
    
    Parameters:
    - data: A pandas DataFrame containing the data to export.
    - filename: The name of the file to save the data to.
    
    Returns:
    - HttpResponse: A response object with the Excel file.
    """
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = f'attachment; filename="{filename}.xlsx"'
    
    with pd.ExcelWriter(response, engine='openpyxl') as writer:
        data.to_excel(writer, index=False, sheet_name='Sheet1')
    
    return response