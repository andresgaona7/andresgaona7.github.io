$pdf_mode = 5;
$xelatex = 'xelatex -interaction=nonstopmode -halt-on-error %O %S';
$out_dir = 'build';

# After a successful build, publish the PDF to the website's static folder,
# so Hugo serves it at /andres-gaona-cv.pdf. Run latexmk from curriculum_vitae/.
END {
  if ($? == 0 && -e "$out_dir/main.pdf" && -d '../static') {
    use File::Copy qw(copy);
    if (copy("$out_dir/main.pdf", '../static/andres-gaona-cv.pdf')) {
      print "Copied $out_dir/main.pdf to ../static/andres-gaona-cv.pdf\n";
    } else {
      warn "Could not copy the CV to ../static: $!\n";
    }
  }
}
