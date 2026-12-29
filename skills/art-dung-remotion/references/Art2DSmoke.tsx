// Starter, not an installed or tested Remotion project. Copy to src/index.tsx
// after matching the authorized Remotion package version and adding local fonts.
// Intended for a 24-frame engine-only proof (not a production video).
import React from 'react';
import {
  AbsoluteFill, Composition, Sequence, staticFile, useCurrentFrame, useVideoConfig,
  interpolate, Easing, registerRoot,
} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {Audio} from '@remotion/media';

await Promise.all([
  loadFont({family: 'ARTRoboto', url: staticFile('fonts/Roboto-Bold-700.ttf'), weight: '700'}),
  loadFont({family: 'ARTAnton', url: staticFile('fonts/Anton-Regular.ttf'), weight: '400'}),
]);

type Props = {label: string; amount: number; voiceFile?: string; sfxFile?: string};
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};

function RevealCard({label, amount}: Pick<Props,'label'|'amount'>) {
  const local = useCurrentFrame(); // local to containing Sequence
  const {fps} = useVideoConfig();
  const enter = Math.max(1, Math.round(0.20 * fps));
  const settle = Math.max(enter + 1, Math.round(0.46 * fps));
  const alpha = interpolate(local, [0, enter], [0, 1], clamp);
  const scale = interpolate(local, [0, enter, settle], [.94, 1.02, 1], {
    ...clamp, easing: Easing.bezier(.16, 1, .3, 1),
  });
  const value = Math.round(interpolate(local, [0, settle], [0, amount], clamp));
  return <div style={{
    position:'absolute', left:95, top:240, width:530, minHeight:124,
    boxSizing:'border-box', background:'#fbe8d4', border:'3px solid #191919',
    boxShadow:'4px 4px 0 #191919', borderRadius:2,
    transformOrigin:'50% 50%', transform:'none', scale, opacity:alpha,
    padding:'14px 24px', textAlign:'center', color:'#191919',
  }}>
    <div style={{fontWeight:700,fontSize:32}}>{label}</div>
    <div style={{fontFamily:'ARTAnton',fontWeight:400,fontSize:58}}>{value.toLocaleString('vi-VN')}</div>
  </div>;
}
function PivotGlyph({idPrefix}: {idPrefix:string}) {
  const frame=useCurrentFrame();
  const {fps}=useVideoConfig();
  const turn=interpolate(frame,[0,Math.max(1,Math.round(.3*fps))],[0,-12],clamp);
  return <svg viewBox="0 0 720 1280" width="100%" height="100%"
      style={{position:'absolute',left:0,top:0}}>
    <defs><clipPath id={idPrefix+'-clip'}><rect x={0} y={0} width={720} height={1280}/></clipPath></defs>
    <g clipPath={'url(#'+idPrefix+'-clip)'}>
      <line x1={83} x2={637} y1={950} y2={950} stroke="#191919" strokeWidth={4}/>
      <g transform={'rotate('+turn+' 240 950)'}>
        <rect x={208} y={850} width={64} height={100} rx={9} fill="#d99877" stroke="#191919" strokeWidth={3}/>
      </g>
    </g>
  </svg>;
}
function Art2DSmoke({label, amount, voiceFile, sfxFile}:Props) {
  const {fps}=useVideoConfig();
  return <AbsoluteFill style={{fontFamily:'ARTRoboto', background:'#f1ece5'}}>
    <PivotGlyph idPrefix="smoke-glyph-1"/>
    <Sequence from={Math.round(.10*fps)} durationInFrames={21}>
      <RevealCard label={label} amount={amount}/>
    </Sequence>
    {voiceFile ? <Audio src={staticFile(voiceFile)} volume={.9}/> : null}
    {sfxFile ? <Sequence from={Math.round(.10*fps)}><Audio src={staticFile(sfxFile)} volume={.3}/></Sequence>:null}
  </AbsoluteFill>;
}
const Root=()=> <Composition id="Art2DSmoke" component={Art2DSmoke} fps={30}
  width={720} height={1280} durationInFrames={24}
  defaultProps={{label:'Kiểm tra tiếng Việt: độ rõ', amount:24}} />;
registerRoot(Root);
