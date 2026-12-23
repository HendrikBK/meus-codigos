Attribute VB_Name = "GerarArquivo"
Sub GerarArquivo()
    
    Open "C:\Users\Conape03\Downloads\Teste.txt" For Output As 1
        
        Dim numero_linha As Integer
        Dim qtd_linhas As Integer
        numero_linha = 2
        qtd_linhas = 0
        
        Dim data_emissao As Date
        data_emissao = Range("C1").Value
        
        Range("A4").Select
        
        If ActiveCell.Value <> "" Then
        
            Print #1, GerarLinhas.GerarPrimeiraLinha(CStr(Format(data_emissao, "YYYYMMDD")))
            
            Do While ActiveCell.Value <> ""
            
                Print #1, GerarLinhas.GerarRegistro(ActiveCell.Row, numero_linha)
                numero_linha = numero_linha + 1
                qtd_linhas = qtd_linhas + 1
                
                Cells(ActiveCell.Row + 1, ActiveCell.Column).Select
                
            Loop
            qtd_linhas = qtd_linhas + 2
            Print #1, GerarLinhas.GerarUltimaLinha(qtd_linhas)
            
        End If
    
    Close

End Sub

