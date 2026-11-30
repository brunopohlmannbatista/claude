from PIL import Image, ImageFilter
S='/tmp/claude-0/-home-user-claude/f57e0210-dc80-5dee-b36d-4721135631a6/scratchpad'
lg=Image.open(S+'/../images/1.webp').convert('RGBA')
a=lg.getchannel('A').point(lambda v:255 if v>40 else 0); lg=lg.crop(a.getbbox())
def selo(src,out,wfrac,margin,halo):
    c=Image.open(src).convert('RGBA'); W,H=c.size
    w=round(W*wfrac); h=round(lg.height*w/lg.width); s=lg.resize((w,h),Image.LANCZOS)
    x=W-w-round(W*margin); y=H-h-round(W*margin)
    if halo:
        sh=Image.new('RGBA',c.size,(0,0,0,0)); pad=round(w*0.35)
        el=Image.new('L',(w+2*pad,h+2*pad),0)
        from PIL import ImageDraw; ImageDraw.Draw(el).ellipse((pad*0.6,pad*0.6,w+pad*1.4,h+pad*1.4),fill=halo)
        el=el.filter(ImageFilter.GaussianBlur(pad*0.45))
        blk=Image.new('RGBA',el.size,(10,8,30,255)); blk.putalpha(el); sh.alpha_composite(blk,(x-pad,y-pad)); c.alpha_composite(sh)
    c.alpha_composite(s,(x,y)); c=c.convert('RGB'); c.save(out+'.jpg',quality=92)
    c.resize((600,round(H*600/W)),Image.LANCZOS).save(out.replace('capa-','miniatura-')+'-600px.jpg',quality=88)
selo(S+'/bitcoin.png','capa-meu-primeiro-bitcoin-juce',0.15,0.025,185)
selo(S+'/sentimentos.png','capa-a-fabrica-de-sentimentos-juce',0.15,0.025,185)
selo(S+'/ex/fi-003.jpg','capa-meu-dia-com-jesus-juce',0.15,0.03,0)
