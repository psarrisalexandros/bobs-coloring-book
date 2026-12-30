# After make-art.js: the stores want these without transparency (Google's 512 icon with it)
from PIL import Image
import glob,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
for f in glob.glob(R+'/docs/store-assets/*.png')+glob.glob(R+'/app/ios/App/App/Assets.xcassets/*/*.png'):
    Image.open(f).convert('RGBA' if 'icon-512' in f else 'RGB').save(f,optimize=True)
