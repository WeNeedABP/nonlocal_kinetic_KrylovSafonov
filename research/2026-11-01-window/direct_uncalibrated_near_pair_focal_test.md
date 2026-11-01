# Two nearby velocity writes defeat growth-only spatial smoothing

Date: 2026-11-01. Author: `/root/direct_route`.
Status: exact two-interaction actual-law focal countertest; audit requested.
This does not refute a time-integrated occupation gain or the Holder target.

The positive theorem HSG needs its tied superlacunary support, and
CMS needs calibration to the mark. The weaker condition
|n|<=C(1+|m|)^a alone does not imply even pointwise spatial
absolute continuity, including the range 0<a<=sigma covered by
HSG's exponent. The following ONE actual coefficient shows this.

Fix 0<sigma<2, p=1+sigma, 0<a<=sigma, a0>epsilon>0,
and T>0. Choose R_j tending to infinity sufficiently rapidly and
put

    U_j=R_j^(1/p),      M_j=R_j^(1/a).

Choose them so the two sets of mark shells |w| approximately
1/U_j and 1/M_j are mutually disjoint for all j, and so their
velocity-C2 tails are summable. This is possible because M_j/U_j
tends to infinity. Let psi be a fixed smooth even nonzero
profile supported in 1<|z|<2, with 0<=psi<=1. Let h=T-s.
Use the negative-cosine coefficient

    k(s,x,v,w)=a0-epsilon sum_j 1_{h in I_j} [
       psi(U_j w) cos(2R_j x-M_j v)
       +psi(M_j w) cos(R_j x-(M_j+R_j h)v)],        (UNP1)

where I_j=[c R_j^(-sigma/p),C R_j^(-sigma/p)] for
fixed 0<c<C, chosen with ample interior margin. Disjoint mark
shells ensure per-mark Fourier variation at most epsilon and
a0-epsilon<=k<=a0+epsilon. The uniform summable generator
tail sum_j[U_j^(sigma-2)+M_j^(sigma-2)] supplies an actual
law from the phase origin by the inherited finite-band construction.

Every active write in UNP1 obeys

    |n|<=2 |m|^a.                                  (UNP2)

For the first phase |m|=M_j; for the second |m|>=M_j.
However the first write is uncalibrated to its mark:
|m||w| is of order M_j/U_j and tends to infinity.
The two velocity frequencies at the same j are close relative
to M_j, so HSG's superlacunary leading-mode domination also fails.

At terminal (t,xi,eta)=(T,R_j,0), keep just the positive
two-event word with the following chosen signs. At elapsed
backward time h_1 in an interior subinterval of I_j, the state
is (R_j,R_j h_1). The first accepted write

    (-2R_j,+M_j)

sends it to (-R_j,M_j+R_j h_1). After an additional free
flight delta=h_2-h_1, the second write at physical time T-h_2
is

    (+R_j,-M_j-R_j h_2).

The resulting state is exactly

    (Xi,Eta)=(0,-2R_j delta).                       (UNP3)

Restrict delta to [c_1 M_j^(-sigma),c_2 M_j^(-sigma)]
for fixed 0<c_1<c_2. Since a<=sigma,

    |Eta|<=2c_2 R_j M_j^(-sigma)<=2c_2.

Also M_j^(-sigma)=o(R_j^(-sigma/p)), so h_2 remains
inside I_j for all large j. The first free-flight hazard is
bounded above on h_1 in that natural time interval. On its
mark shell, eta/U_j=R_j h_1/U_j stays in a fixed compact
positive interval, so the accepted first-channel rate is at
least c epsilon U_j^sigma. Integrating h_1 over an interval
of length c U_j^(-sigma) yields a fixed factor c epsilon.

During the second flight, the velocity frequency is
M_j+R_j h_1-R_j u=M_j(1+o(1)) uniformly for
0<=u<=c_2 M_j^(-sigma), because U_j/M_j tends to zero
and R_j M_j^(-sigma)/M_j tends to zero. The second-channel
accepted rate is therefore at least c epsilon M_j^sigma,
and its free-flight attenuation is bounded below by a positive
constant. Integrating delta over the chosen interval yields
another fixed factor c epsilon.

After the second event Xi=0 and |Eta| is uniformly bounded.
The remaining free reward is at least exp(-C T). All Fourier
words are nonnegative for UNP1, so this one word proves

    f(T,R_j,0)>=c_* epsilon^2>0                    (UNP4)

for every sufficiently large j, with one coefficient and a
constant independent of j. Its spatial law at T has singular
component of mass at least c_*epsilon^2 by the same Fourier
Lebesgue-decomposition argument as in CCF.

This is not a contradiction to HSG or CMS: their respective
superlacunary leading-frequency and per-mark calibration
hypotheses are both deliberately absent here. It also does
not rule out an integrated-in-time spatial occupation bound.
The construction singles out one physical terminal time, and
no positive occupation mass of singular focal times is claimed.
