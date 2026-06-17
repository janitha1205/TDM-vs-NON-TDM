import numpy as np
import matplotlib.pyplot as plt
def model_non_TDM(xn,xn1,dt):
    x=xn[0]
    x_dot=xn[1]
    x1=xn1[0]
    x1_dot=xn1[1]
    g=9.81
    M=1000
    k=10000
    c=25000
    x_dot_dot=-g+(k/M)*(x1-x)+(c/M)*(x1_dot-x_dot)
    x_dot=x_dot_dot*dt
    x=x+x_dot*dt+0.5*x_dot_dot*dt*dt
    return x ,x_dot
def model_TDM(xn,xn1,xn2,dt):
    x=xn[0]
    x_dot=xn[1]
    x1=xn1[0]
    x1_dot=xn1[1]
    x2=xn2[0]
    x2_dot=xn2[1]
    g=9.81
    M=2000
    m=10
    k=10000
    k2=1
    c=25000
    c2=2
    x2_dot_dot=-g-(k2/m)*(x2-x)-(c2/m)*(x2_dot-x_dot)

    x_dot_dot=-g+(k/M)*(x1-x)+(c/M)*(x1_dot-x_dot)+(k2/m)*(x2-x)+(c2/m)*(x2_dot-x_dot)
    x_dot=x_dot_dot*dt
    x=x+x_dot*dt+0.5*x_dot_dot*dt*dt
    x2_dot+=x2_dot_dot*dt
    x2+=x2_dot*dt+0.5*x2_dot_dot*dt*dt
    return x ,x_dot,x2,x2_dot

dim=200
val=100
dt=1/val
np.random.seed(42)
t_signal = np.zeros(dim)
x_0=np.zeros(dim)
x_1=np.zeros(dim)
x0=np.zeros(dim)
x1=np.zeros(dim)
x_10=np.zeros(dim)
x_11=np.zeros(dim)
t=0
k=0
xn11l=0
xnl=0
xn=0
xn2=0
xn01=0
xn02=0
xn21=0
xn22=0
while (t < (dim/val)):
    t_signal[k]=t
    xn11 = 3.2*np.cos(5*np.pi*t+np.pi/3) + 1.5 * np.sin(2*np.pi*t+np.pi/8) + 1.5 * np.random.randn()
    xn12=(xn11-xn11l)/dt
  
    xn11l=xn11
    xn01,xn02,xn21,xn22=model_TDM([xn01,xn02],[xn11,xn12],[xn21,xn22],dt)
    xn,xn2=model_non_TDM([xn,xn2],[xn11,xn12],dt)
    x_0[k]=xn
    x_1[k]=xn2
    x_10[k]=xn01
    x_11[k]=xn02
    x0[k]=xn11
    x1[k]=xn12
    t=t+dt
    k=k+1
    
    

fig, axes = plt.subplots(2, 1, figsize=(10, 10))


axes[0].plot(t_signal, x0, color='blue', alpha=0.6, label='disturbance')
axes[0].plot(t_signal, x_0, color='black', lw=2, label='vibration')
axes[0].plot(t_signal, x_10, color='green', lw=2, label='vibration TDM')
axes[0].set_title("amplitude")
axes[0].legend()

""" im = axes[1].imshow(coefficients, aspect='auto', cmap='jet', 
                     extent=[t_signal[0], t_signal[-1], scales[-1], scales[0]])
axes[1].set_title(" spectrum (Scalogram View)")
axes[1].set_ylabel("Scales (Width)")
fig.colorbar(im, ax=axes[1], label='Intensity')
"""

axes[1].plot(t_signal, x1 ,color='blue', lw=2, label='distabance velocity')
axes[1].plot(t_signal, x_1, color='black', lw=2, label='vibration velosity')
axes[1].plot(t_signal, x_11, color='green', lw=2, label='vibration velosity TDM')
axes[1].set_title("vibration velosity")
axes[1].legend() 

for ax in [axes[0], axes[1]]:
    ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
