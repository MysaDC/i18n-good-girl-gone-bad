# Render the localized start-up UI. Ren'Py reads it before any RPY can run.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName PresentationFramework
$source = Join-Path $PSScriptRoot 'boot.xaml'
$stream = [IO.File]::OpenRead($source)
try {
    $context = [Windows.Markup.ParserContext]::new()
    $context.BaseUri = [Uri]::new($source, [UriKind]::Absolute)
    $ui = [Windows.Markup.XamlReader]::Load($stream, $context)
} finally {
    $stream.Dispose()
}
$size = [Windows.Size]::new($ui.Width, $ui.Height)
$ui.Measure($size)
$ui.Arrange([Windows.Rect]::new($size))
$ui.UpdateLayout()
$bitmap = [Windows.Media.Imaging.RenderTargetBitmap]::new(
    $ui.Width, $ui.Height, 96, 96, [Windows.Media.PixelFormats]::Pbgra32)
$bitmap.Render($ui)
$png = [Windows.Media.Imaging.PngBitmapEncoder]::new()
$png.Frames.Add([Windows.Media.Imaging.BitmapFrame]::Create($bitmap))
$output = [IO.File]::Create((Join-Path $PSScriptRoot 'assets/zh_boot.png'))
try {
    $png.Save($output)
} finally {
    $output.Dispose()
}
