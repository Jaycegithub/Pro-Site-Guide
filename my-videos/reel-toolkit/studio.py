import numpy as np, wave
from pedalboard import Pedalboard, HighpassFilter, LowShelfFilter, PeakFilter, HighShelfFilter, Compressor, Limiter, Gain, Reverb
w=wave.open('st1.wav'); sr=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
board=Pedalboard([HighpassFilter(70),
 LowShelfFilter(cutoff_frequency_hz=140,gain_db=3.0,q=0.7),
 PeakFilter(cutoff_frequency_hz=300,gain_db=-2.5,q=1.0),
 PeakFilter(cutoff_frequency_hz=2800,gain_db=2.0,q=0.9),
 PeakFilter(cutoff_frequency_hz=5200,gain_db=1.5,q=1.2),
 HighShelfFilter(cutoff_frequency_hz=9000,gain_db=2.0,q=0.7),
 Compressor(threshold_db=-22,ratio=2.5,attack_ms=10,release_ms=140),
 Compressor(threshold_db=-12,ratio=4,attack_ms=3,release_ms=70),
 Gain(gain_db=3),
 Reverb(room_size=0.12,damping=0.75,wet_level=0.035,dry_level=0.97,width=0.3),
 Limiter(threshold_db=-1.5,release_ms=100)])
y=board(a.reshape(1,-1),sr).reshape(-1)
o=wave.open('st2.wav','w'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); o.close()
