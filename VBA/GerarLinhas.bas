Attribute VB_Name = "GerarLinhas"
Public Function GerarPrimeiraLinha(data As String) As String

    Dim TextoLinha As String
    
    TextoLinha = "01REMESSA01COBRANCA" & PadString.CreateEmptyString(7, " ") & "9512917122808000144" & PadString.CreateEmptyString(31, " ") & "748SICREDI" & PadString.CreateEmptyString(8, " ") & data & PadString.CreateEmptyString(8, " ") & "0000001" & PadString.CreateEmptyString(273, " ") & "2.00" & "000001"
    
    GerarPrimeiraLinha = TextoLinha

End Function


Public Function GerarUltimaLinha(linhas As Integer) As String

    Dim TextoLinha As String
    
    TextoLinha = "9" & "1" & "748" & "95129" & PadString.CreateEmptyString(384, " ") & PadString.PadString(CStr(linhas), 6, "0")
    
    GerarUltimaLinha = TextoLinha

End Function

Public Function GerarRegistro(linha As Integer, numero_linha_arquivo As Integer) As String
        
        Dim data_vencimento As String
        Dim data_instrucao As String
        Dim data_emissao As String
        Dim valor As Integer
        Dim linha_str As String
        Dim numero_boleto As String
        
        data_instrucao = Format(Cells(1, 3).Value, "YYYYMMDD")
        
        data_emissao = Format(Cells(1, 3).Value, "DDMMYY")
        
        linha_str = "1AAA" & PadString.CreateEmptyString(12, " ") & "AAB" & PadString.CreateEmptyString(28, " ")
        
        numero_boleto = Cells(linha, 4).Value
               
        data_vencimento = Format(Cells(linha, 3).Value, "DDMMYY")
        
        valor = Cells(linha, 2).Value * 100
        
        dados = Split(Cells(linha, 1), " — ")
        
        linha_str = linha_str & numero_boleto & PadString.CreateEmptyString(6, " ") & data_instrucao & " N B0000    00000000000000" & PadString.CreateEmptyString(12, "0") & "01" & PadString.CreateEmptyString(10, " ") & data_vencimento & PadString.PadString(CStr(valor), 13, "0") & PadString.CreateEmptyString(9, " ") & "AN" & data_emissao & PadString.CreateEmptyString(62, "0") & "20" & dados(1) & PadString.PadString(CStr(dados(0)), 40, " ") & PadString.PadString(CStr(dados(2)), 40, " ") & PadString.CreateEmptyString(11, "0") & " " & dados(3) & "00000" & PadString.CreateEmptyString(55, " ") & PadString.PadString(CStr(numero_linha_arquivo), 6, "0")
        
        GerarRegistro = linha_str
   
End Function
