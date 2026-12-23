Attribute VB_Name = "PadString"
Public Function PadString(original As String, length As Integer, symbol As String, Optional side As String = "left") As String

    If Len(original) >= length Then
        PadString = original
    Else
        Do While Len(original) < length
            If side = "left" Then
                original = symbol & original
            Else
                original = original & symbol
            End If
        Loop
        PadString = original
    End If

End Function

Public Function CreateEmptyString(length As Integer, symbol As String) As String

    Dim str As String
    
    str = symbol
    
    Do While Len(str) < length
        str = symbol & str
    Loop
    
    CreateEmptyString = str

End Function
