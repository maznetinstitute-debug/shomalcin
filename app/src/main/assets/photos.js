function productPhoto(f){return f.localPhoto || (f.photo && /^https:\/\//i.test(f.photo)?f.photo:'cat0.png');}
