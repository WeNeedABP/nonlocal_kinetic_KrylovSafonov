# A positive creation-cost estimate for even one-dimensional envelopes

Version ECG1, 2026-10-25. Author: `/root/compactness_rigidity`.
**Complete auxiliary candidate, author-checked; separate review needed.**
This proves the bounded-product creation-cost benchmark in a strict
subclass. The additional assumption Gamma(t,x,v)=Gamma(t,x,-v) is NOT
part of the target and is NOT inferred from increment symmetry of K.

## ECG1 — Setup and the exact energy identity

Let d=1, velocities lie in [-R,R], and the spatial domain be an interval.
Let Gamma>=0 be classical in the interior, continuous with zero initial,
spatial-boundary and velocity-boundary data, concave and EVEN in v.
Assume T Gamma>=0. For the direct smooth calculation assume bounded
velocity slopes up to the velocity boundary. Define

    H=-Gamma_vv>=0, S=Gamma_t+v Gamma_x>=0,
    J(t,x)=integral_(-R)^R S H dv,
    E(t,x)=integral_(-R)^R Gamma_v^2 dv.

Evenness and the causal inequality at both v and -v imply

    Gamma_t(t,x,v)>=|v Gamma_x(t,x,v)|>=0.        (ECG1.1)

In particular every fixed physical velocity value is nondecreasing in
time. Also Gamma_x and H are even in v, so the transport term in J
has zero velocity integral. Integration by parts, with Gamma_t=0 on
the velocity boundary, gives

    J=integral Gamma_t H dv=(1/2)partial_t E,
    E(t,x)=2 integral_0^t J(s,x)ds.              (ECG1.2)

This is the precise place where the extra symmetry is used. The
transport integral need not vanish without it.

The same identity has a canonical Legendre interpretation. Put

    F(t,x,p)=sup_(|v|<=R)[Gamma(t,x,v)-pv].

Then F is even in p, F_p is odd, and F_x is even, so the transport term
in integral [F_t-F_p F_x]dp again vanishes. The elementary dual-energy
identity is

    integral_R [F-R|p|]dp=E/2.                    (ECG1.3)

For example, when the velocity slopes are bounded this follows by
integration by parts in p and the monotone gradient change of variables;
linear pieces are handled by the associated monotone graph. Explicitly,
with rho=F_pp as a measure, integration by parts gives the left side
=(1/2)integral p^2 rho(dp), and the latter is
(1/2)integral Gamma_v(v)^2dv. Consequently the canonical Legendre J
satisfies ECG1.2 whenever time differentiation and integration are
justified. The theorem below can be read only in its smooth version;
no unsupported general nonsmooth chain rule is needed for it.

## ECG2 — The energy controls every ordered time increment

If t2>=t1, set w(v)=Gamma(t2,x,v)-Gamma(t1,x,v). By ECG1.1, w>=0 and
w vanishes at the velocity endpoints. Concavity at time t1 gives

    E(t2,x)-E(t1,x)
       =integral w_v^2dv+2 integral Gamma_v(t1,x,v)w_vdv
       =integral w_v^2dv+2 integral H(t1,x,v)w(v)dv
       >=integral w_v^2dv.

For any zero-boundary function w on [-R,R], applying Cauchy--Schwarz
to the two intervals from a point of maximum to the two endpoints yields

    ||w||_infinity^2 <=(R/2) integral w_v^2dv.

Hence

    ||Gamma(t2,x,.)-Gamma(t1,x,.)||_infinity^2
                       <=R integral_(t1)^(t2) J(s,x)ds. (ECG2.1)

In particular, J<=J0 implies a pointwise temporal one-half modulus,
with constant sqrt(R J0). This is stronger than a bound only on the
global spatial maximum.

## ECG3 — A quantitative lower bound for total creation cost

Suppose J<=J0 with J0>0, and Gamma(t*,x*,v*)>=m>0. Even concavity
places the maximum of that fiber at zero, so Gamma(t*,x*,0)>=m.
From ECG2.1 and the initial condition,

    t*>=m^2/(R J0).

Put h=m^2/(16 R J0). Then

    Gamma(t*-h,x*,0)>=3m/4.                      (ECG3.1)

Concavity gives Gamma(t*-h,x*,v)>=3m/8 for |v|<=R/2. Transporting
forward by h at each such fixed velocity gives

    Gamma(t*,x,0)>=3m/8
                   whenever |x-x*|<=Rh/2.        (ECG3.2)

The last step uses even concavity at the receiving fiber. These
segments remain inside the spatial interval: otherwise their first
exit would carry a positive value to the zero spatial boundary.

The same two-endpoint Cauchy--Schwarz inequality applied to Gamma
itself gives E(t*,x)>=2 Gamma(t*,x,0)^2/R. Integrating ECG1.2 over
the spatial interval in ECG3.2 therefore proves

    integral_0^(t*) integral_Omega J(t,x)dxdt
       >=9m^2 h/64
       =9m^4/(1024 R J0).                        (ECG3.3)

Thus, in this even one-dimensional subclass,

    (sup Gamma)^4 <= (1024/9) R ||J||_infinity
                                      integral J.       (ECG3.4)

Approximating a nonattained supremum gives the same assertion. If
D=(T Gamma)(-Gamma_vv)<=1 pointwise, then J<=2R and

    integral D dt dx dv=integral J dt dx
                          >=9m^4/(2048 R^2).    (ECG3.5)

This answers the bounded-product/vanishing-total-cost question
positively for this subclass: height one cannot coexist with
D<=1 and integral D tending to zero.

## ECG4 — Interior spatial modulus under J-infinity control

For completeness, combine ECG2.1 with the nearly lossless two-chord
steering CEG5. On a compact interior velocity band and for a small
spatial displacement delta_x, choose a positive time gap h. Steering
from (t-h,x,v) to (t,x+delta_x,v) loses at most
C M|delta_x|/h, where M=||Gamma||_infinity. The temporal increment at
the fixed earlier spatial point costs at most sqrt(R J0 h).
Reversing the two spatial points therefore gives

    |Gamma(t,x+delta_x,v)-Gamma(t,x,v)|
       <=C [sqrt(R J0 h)+M|delta_x|/h],           (ECG4.1)

provided h<=t and the steering segments remain in the compact domain.
Optimizing h gives a local one-third spatial modulus. Concavity and
the height bound also give a local velocity Lipschitz bound. These
moduli make the bounded-J family compact on fixed interior sets.
The creation-cost conclusion ECG3 was proved directly and does not
rely on an unproved weak-continuity statement for the general kinetic
Monge--Ampere product.

## Exact limitation

Increment-even kernels do not imply that their solutions or causal
majorants are even functions of velocity. For a general Gamma,

    J=(1/2)E_t+integral v Gamma_x(-Gamma_vv)dv,

and the last term has no proved favorable sign. Symmetrizing Gamma
in v need not preserve T Gamma>=0. Therefore ECG3.4–5 cannot be applied
to the unrestricted causal envelope or to the original target without
a further argument. This note isolates a positive creation mechanism
and the exact asymmetry term still preventing its generalization.
