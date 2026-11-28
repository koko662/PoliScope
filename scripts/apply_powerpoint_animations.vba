' ==============================================================================
' PoliScope FYP Defense Presentation - Native Animation & Transition Macro
' ==============================================================================
' Instructions:
' 1. Open 'PoliScope_FYP_Presentation.pptx' in Microsoft PowerPoint.
' 2. Press [Alt + F11] to open the Visual Basic for Applications (VBA) editor.
' 3. Click 'Insert' -> 'Module' in the top menu.
' 4. Paste this entire code into the module window.
' 5. Press [F5] (or click the Green Run button).
' 6. Close the VBA window and press [F5] in PowerPoint to start the animated Slide Show!
' ==============================================================================

Sub ApplyPoliScopeAnimationsAndTransitions()
    Dim sld As Slide
    Dim shp As Shape
    Dim eff As Effect
    Dim shapeCount As Integer
    Dim titleTopLimit As Single
    
    ' Limit above which shapes are considered header/title (not animated)
    titleTopLimit = 115 ' Points
    
    For Each sld In ActivePresentation.Slides
        ' ----------------------------------------------------------------------
        ' 1. Apply Professional Slide Transitions
        ' ----------------------------------------------------------------------
        With sld.SlideShowTransition
            .AdvanceOnClick = msoTrue
            .Speed = ppTransitionSpeedMedium
            
            Select Case sld.SlideIndex
                Case 1, 19, 20
                    ' Title, Executive Summary, Q&A Closing: Smooth Fade
                    .EntryEffect = ppEffectFade
                Case 5, 7, 10, 14
                    ' Heatmap, Correlation Matrix, Data Split, Simulator: Wipe Right
                    .EntryEffect = ppEffectWipeRight
                Case Else
                    ' Content slides: Modern Keynote Push Left
                    .EntryEffect = ppEffectPushLeft
            End Select
        End With
        
        ' ----------------------------------------------------------------------
        ' 2. Clear Any Existing Conflicting Animations on This Slide
        ' ----------------------------------------------------------------------
        Do While sld.TimeLine.MainSequence.Count > 0
            sld.TimeLine.MainSequence(1).Delete
        Loop
        
        ' ----------------------------------------------------------------------
        ' 3. Apply Inside-Content Sequential Entrance Animations
        ' ----------------------------------------------------------------------
        ' Loop through shapes and animate cards, figures, tables, and stat boxes
        For Each shp In sld.Shapes
            ' Exclude background rectangles (covering full slide width) and top headers
            If shp.Top > titleTopLimit And shp.Width < (ActivePresentation.PageSetup.SlideWidth - 30) Then
                
                ' Add Fade entrance effect on click
                Set eff = sld.TimeLine.MainSequence.AddEffect( _
                    Shape:=shp, _
                    effectId:=msoAnimEffectFade, _
                    Trigger:=msoAnimTriggerOnPageClick)
                
                eff.Timing.Duration = 0.35 ' 350ms smooth entrance
            End If
        Next shp
    Next sld
    
    MsgBox "Success! All 20 slides in PoliScope presentation have been configured with native transitions and inside-element entrance animations. Press F5 to view the slide show!", vbInformation, "PoliScope Animations Ready"
End Sub
