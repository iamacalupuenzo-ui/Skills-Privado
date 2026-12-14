# Graba o fotografía la página abierta en una ventana de Chrome del usuario (Windows).
# Uso: powershell -File grabar_ventana.ps1 -Titulo "GEAMEDIC 2026" -Salida C:\ruta\tomas -Pasos "pct 0;espera 1500;paso inicio 2200"
# Pasos separados por ';':
#   pct N              desplaza la página al N % (salto)
#   rueda N            desplaza N píxeles con la rueda, suave (positivo = baja)
#   ir X Y             mueve el puntero a X,Y en coordenadas de la página
#   desliza X0 Y0 X1 Y1 mueve el puntero con suavidad
#   clic               clic izquierdo donde esté el puntero
#   espera MS          pausa
#   foto NOMBRE        guarda NOMBRE.png con la vista actual
#   graba NOMBRE SEG   empieza a grabar NOMBRE.mp4 durante SEG segundos (sigue con los pasos)
#   fin                espera a que termine la grabación
#   paso PREFIJO MS    fotografía la página entera por tramos: PREFIJO-NN-Y.png
# Chrome pasa al frente mientras dura (sin foco, Chrome deja de animar) y al final vuelve
# la ventana que estaba activa. Si la pestaña cambia o el usuario activa otra ventana, se detiene.
param([Parameter(Mandatory)][string]$Titulo,[Parameter(Mandatory)][string]$Salida,[Parameter(Mandatory)][string]$Pasos,[int]$Tramo=0)
Add-Type -AssemblyName UIAutomationClient,UIAutomationTypes,System.Drawing
Add-Type -Namespace N -Name U -MemberDefinition '[DllImport("user32.dll")]public static extern bool SetForegroundWindow(IntPtr h);[DllImport("user32.dll")]public static extern IntPtr GetForegroundWindow();[DllImport("user32.dll")]public static extern uint GetWindowThreadProcessId(IntPtr h,IntPtr p);[DllImport("user32.dll")]public static extern bool AttachThreadInput(uint a,uint b,bool c);[DllImport("user32.dll")]public static extern bool BringWindowToTop(IntPtr h);[DllImport("user32.dll")]public static extern bool SetCursorPos(int x,int y);[DllImport("user32.dll")]public static extern void mouse_event(uint f,int x,int y,int d,IntPtr e);[DllImport("kernel32.dll")]public static extern uint GetCurrentThreadId();'
$ci=[Globalization.CultureInfo]::InvariantCulture
$A=[System.Windows.Automation.AutomationElement]
New-Item -ItemType Directory -Force $Salida | Out-Null
function Activa([IntPtr]$h){ $fg=[N.U]::GetForegroundWindow(); $t1=[N.U]::GetWindowThreadProcessId($fg,[IntPtr]::Zero); $t2=[N.U]::GetCurrentThreadId(); [void][N.U]::AttachThreadInput($t2,$t1,$true); [void][N.U]::BringWindowToTop($h); [void][N.U]::SetForegroundWindow($h); [void][N.U]::AttachThreadInput($t2,$t1,$false); Start-Sleep -Milliseconds 300; [N.U]::GetForegroundWindow() -eq $h }
$p=Get-Process chrome -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowTitle -like "*$Titulo*" } | Select-Object -First 1
if(-not $p){ "No hay una ventana de Chrome con la pestana '$Titulo' visible. Pide al usuario que la deje activa."; exit 2 }
$h=$p.MainWindowHandle; $w=$A::FromHandle($h); $previa=[N.U]::GetForegroundWindow()
function Bien { ($w.Current.Name -like "*$Titulo*") -and ([N.U]::GetForegroundWindow() -eq $h) }
function Doc { $c=New-Object System.Windows.Automation.PropertyCondition($A::ControlTypeProperty,[System.Windows.Automation.ControlType]::Document)
 foreach($d in $w.FindAll([System.Windows.Automation.TreeScope]::Descendants,$c)){ $o=$null; if($d.TryGetCurrentPattern([System.Windows.Automation.ScrollPattern]::Pattern,[ref]$o) -and $o.Current.VerticallyScrollable){ return @($d,$o) } } }
$rec=$null
if(-not (Activa $h)){ "No pude poner Chrome al frente"; exit 5 }
try{
 $doc=Doc; if(-not $doc){ "No encuentro una pagina desplazable en la pestana"; exit 3 }
 $r=$doc[0].Current.BoundingRectangle
 $X=[int]$r.X; $Y=[int]$r.Y; $W=[int]($r.Width-16); $W-=$W%2; $H=[int]$r.Height-1; $H-=$H%2
 if($Tramo -le 0){ $Tramo=[int]($H*0.83) }
 "vista: $W x $H en $X,$Y"
 [void][N.U]::SetCursorPos($X+$W-50,$Y+$H/2)
 foreach($paso in $Pasos.Split(';')){
  if(-not (Bien)){ "Interrumpido en: $paso (cambio la pestana o la ventana activa)"; break }
  $q=$paso.Trim().Split(' ')
  switch($q[0]){
   'ir' { [void][N.U]::SetCursorPos($X+[int]$q[1],$Y+[int]$q[2]) }
   'desliza' { $x0=[int]$q[1];$y0=[int]$q[2];$x1=[int]$q[3];$y1=[int]$q[4]; for($i=1;$i -le 30;$i++){ $k=$i/30; $e=$k*$k*(3-2*$k); [void][N.U]::SetCursorPos($X+[int]($x0+($x1-$x0)*$e),$Y+[int]($y0+($y1-$y0)*$e)); Start-Sleep -Milliseconds 14 } }
   'clic' { [N.U]::mouse_event(2,0,0,0,[IntPtr]::Zero); Start-Sleep -Milliseconds 40; [N.U]::mouse_event(4,0,0,0,[IntPtr]::Zero) }
   'pct' { $doc[1].SetScrollPercent([System.Windows.Automation.ScrollPattern]::NoScroll,[double]::Parse($q[1],$ci)) }
   'rueda' { $t=[int]$q[1]; $n=[Math]::Max(1,[int]([Math]::Abs($t)/12)); for($i=0;$i -lt $n;$i++){ [N.U]::mouse_event(0x800,0,0,-[Math]::Sign($t)*10,[IntPtr]::Zero); Start-Sleep -Milliseconds 8 } }
   'espera' { Start-Sleep -Milliseconds ([int]$q[1]) }
   'foto' { $b=New-Object System.Drawing.Bitmap $W,$H; $g=[System.Drawing.Graphics]::FromImage($b); $g.CopyFromScreen($X,$Y,0,0,$b.Size); $b.Save("$Salida\$($q[1]).png"); $g.Dispose(); $b.Dispose() }
   'graba' { $rec=Start-Process ffmpeg -ArgumentList "-hide_banner -loglevel error -y -filter_complex `"ddagrab=output_idx=0:draw_mouse=0:framerate=60:offset_x=$($X):offset_y=$($Y):video_size=$($W)x$($H),hwdownload,format=bgra,format=yuv420p[v]`" -map [v] -t $($q[2]) -c:v libx264 -preset ultrafast -crf 14 `"$Salida\$($q[1]).mp4`"" -PassThru -WindowStyle Hidden; Start-Sleep -Milliseconds 900 }
   'fin' { if($rec){ [void]$rec.WaitForExit(30000) } }
   'paso' { $s=$doc[1]; $total=$H/$s.Current.VerticalViewSize*100; "alto $($q[1]): $([math]::Round($total))"; $max=$total-$H; $i=0
     for($y=0;;$y+=$Tramo){ if(-not (Bien)){ "Interrumpido"; break }; $yy=[Math]::Min($y,$max); $s.SetScrollPercent([System.Windows.Automation.ScrollPattern]::NoScroll,100*$yy/$max); Start-Sleep -Milliseconds ([int]$q[2])
       $b=New-Object System.Drawing.Bitmap $W,$H; $g=[System.Drawing.Graphics]::FromImage($b); $g.CopyFromScreen($X,$Y,0,0,$b.Size); $b.Save(("$Salida\$($q[1])-{0:00}-{1}.png" -f $i,[int]$yy)); $g.Dispose(); $b.Dispose(); $i++; if($yy -ge $max){break} } }
   default { "Paso desconocido: $paso" }
  }
 }
}finally{ if($rec -and -not $rec.HasExited){ $rec.Kill() }; [void](Activa $previa) }
