Attribute VB_Name = "GerarCSV"
Sub GerarCSV()

    If Dir(Range("E3").Value, vbDirectory) <> Empty Then
    
        Dim sheet_name As String
        
        sheet_name = "\" & ActiveSheet.Name & ".csv"
    
        Open Range("E3").Value & sheet_name For Output As 1
        
        Dim dia As String
        Dim mes As String
        Dim ano As String
                     
        mes = PadString.PadString(Range("D2").Value, 2, "0", "left")
        
        ano = Range("D3").Value
        
        Dim date_concat As String
        
        date_concat = "/" & mes & "/" & ano
    
        Range("A6").Select
        
        Do While ActiveCell.Value <> ""
            dia = PadString.PadString(ActiveCell.Value, 2, "0", "left")
            Dim cod_dedutivel As String
            If Cells(ActiveCell.Row, 2) = "SIM" Or Cells(ActiveCell.Row, 2) = "" Then
                cod_dedutivel = "P10"
            Else
                cod_dedutivel = "P11"
            End If
            Dim codigo As String
            codigo = cod_dedutivel & ".01.000" & Left(Cells(ActiveCell.Row, 3).Value, 2)
            
            Print #1, dia & date_concat & ";" & codigo & ";" & Cells(ActiveCell.Row, 4).Value & ";" & Cells(ActiveCell.Row, 5).Value
            Cells(ActiveCell.Row + 1, ActiveCell.Column).Select
        Loop
        
        MsgBox "Arquivo gerado com sucesso!", vbInformation, "Sucesso"
    
        Close 1
    Else
        MsgBox "Diretório " & Range("H3").Value & " não existe ou é inválido!"
        End
    End If

End Sub
