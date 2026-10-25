# Critical logarithmic concentration and a supremum geometric bound

Date: 2026-10-25. Author: `/root/uniform_switching`.

**Complete auxiliary candidates, author checked.** These address the smooth
geometric benchmark in `causal_concave_envelope_20261025.md`, not its
nonsmooth normal-map construction and not the nonlocal Holder target.
Write T=partial_t+v dot grad_x and

    Q_Gamma=(T Gamma) det(-D_v^2 Gamma).

The first result refutes the previously undecided critical L^(d+1)
benchmark. The second is a positive L-infinity maximum principle for
the same product; it gives no small-receiving-set modulus.

## CCT1 — Even the critical exponent q=d+1 is insufficient

Fix d>=1 and R=1/4. Choose a fixed smooth nondecreasing theta:R->[0,1]
which is zero on (-infinity,0] and one on [1,infinity), and set

    H(z)=int_0^z theta(a) da.

Thus H is smooth and nonnegative, H=0 on z<=0, and
(z-1)_+<=H(z)<=z_+. For 0<epsilon<R exp(-2), put

\[
 L_\epsilon=\log(R/\epsilon),\qquad
 S_\epsilon(t,x)=1-t+\sqrt{|x|^2+\epsilon^2},
 \qquad
 A_\epsilon(t,x)=\frac1{L_\epsilon}
       H\!\left(\log\frac R{S_\epsilon(t,x)}\right),
 \tag{CCT1.1}
\]

and, on [0,1] times R^d times closed(B_1), define

\[
 \Gamma_\epsilon(t,x,v)=A_\epsilon(t,x)(1-|v|^2).
 \tag{CCT1.2}
\]

All these functions are smooth on a neighborhood of the indicated compact
time interval and interior velocity domain. They are nonnegative,
velocity-concave, and zero at time zero, at the velocity boundary, and
near the spatial boundary of B_1. Moreover

\[
 T\Gamma_\epsilon\ge0,\qquad
 \sup\Gamma_\epsilon\longrightarrow1,
 \qquad
 \int_{[0,1]\times B_1\times B_1}Q_{\Gamma_\epsilon}^{d+1}
       \,dt\,dx\,dv
       \le C_d L_\epsilon^{-d}\longrightarrow0.
 \tag{CCT1.3}
\]

Consequently no bound of sup Gamma by any positive power of the
unweighted L^(d+1) norm of Q can hold under these smooth constraints.
The same example has weak-L^(d+1) norm of Q at most C_d/L_epsilon.

**Proof.** On the domain S_epsilon>=epsilon, so 0<=A_epsilon<=1.
The support lies in S_epsilon<R; in particular it lies inside |x|<R
and t>1-R. At (t,x,v)=(1,0,0), its value is at least 1-1/L_epsilon.
Differentiating, with z=log(R/S_epsilon), gives exactly

\[
 T\Gamma_\epsilon
 ={(1-|v|^2)\theta(z)\over L_\epsilon S_\epsilon}
   \left(1-{v\cdot x\over\sqrt{|x|^2+\epsilon^2}}\right)\ge0,
 \qquad -D_v^2\Gamma_\epsilon=2A_\epsilon I.
 \tag{CCT1.4}
\]

In particular

\[
 0\le Q_{\Gamma_\epsilon}
 \le {C_d\over L_\epsilon S_\epsilon}
                         \mathbf1_{\{S_\epsilon<R\}}.
 \tag{CCT1.5}
\]

Set u=1-t and r=|x|. Integration first in u, enlarged to [0,infinity),
gives

\[
 \begin{split}
 \int_0^1\int_{B_R}S_\epsilon^{-d-1}\,dx\,dt
 &\le {1\over d}\int_{B_R}(|x|^2+\epsilon^2)^{-d/2}dx\\
 &\le C_d\left[1+\log(R/\epsilon)\right].
 \end{split}                                           \tag{CCT1.6}
\]

The last inequality splits r at epsilon; below epsilon the integral
is bounded, and above epsilon its radial integrand is at most 1/r.
Equations CCT1.5--6 prove CCT1.3. Also S_epsilon>=u+|x|, so the
spacetime volume of {S_epsilon<a} is at most C_d a^(d+1).
Applying this to CCT1.5 gives the asserted weak-L^(d+1) bound, including
the bounded velocity volume.

Taking Gamma_epsilon itself as obstacle makes it its own least admissible
causal velocity-concave majorant. Thus this is an envelope counterexample
in the same precise sense as CCE4, not merely a profile outside the
admissible class. It strengthens that subcritical test to the critical
Lebesgue exponent. It does not refute estimates for q>d+1 or the critical
Lorentz space L^(d+1,1).

The same obstruction applies after integrating the product in velocity.
For every fixed 0<rho<=1, put

    J_epsilon(t,x)=int_(B_rho) Q_(Gamma_epsilon)(t,x,v) dv.

The odd v term integrates to zero, giving the exact formula

\[
 J_\epsilon=c_{d,\rho} A_\epsilon^d(A_\epsilon)_t,
 \qquad
 c_{d,\rho}=2^d\int_{B_\rho}(1-|v|^2)dv>0.
 \tag{CCT1.7}
\]

Hence the same proof gives
int J_epsilon^(d+1) dt dx<=C_(d,rho)L_epsilon^(-d) and
||J_epsilon||_(L^(d+1,infinity))<=C_(d,rho)/L_epsilon.
Thus fiber integration does not rescue this critical Lebesgue exponent.

At the peak T Gamma_epsilon=1/(L_epsilon epsilon), which diverges.
Thus this construction is not a bounded-source counterexample to the
kinetic PDE. Its role is solely the geometric product benchmark.

## CCT2 — A positive supremum bound for the smooth product

Let Gamma be continuous on [0,T0] times closed(B_L) times closed(B_1),
classical on the interior, nonnegative, velocity-concave, and satisfy
T Gamma>=0. Suppose Gamma=0 at time zero and on both spatial and
velocity boundaries. Assume the relevant derivatives are continuous
at interior points with t>0. If

    M=sup Q_Gamma<infinity,

then

\[
 \sup\Gamma\le [(d+1) M T_0]^{1/(d+1)}.
 \tag{CCT2.1}
\]

This is only an L-infinity geometric bound. It is useful as a consistency
check and does not imply projected occupation or any finite-q estimate.

**Proof.** Put g(v)=sqrt(1-|v|^2). Its negative Hessian is

\[
 -D^2g=g^{-1}I+g^{-3}v\otimes v,
 \qquad \det(-D^2g)=g^{-d-2}.
 \tag{CCT2.2}
\]

For any m>M and eta>0 use the barrier

\[
 W(t,v)=[(d+1)m(t+\eta)]^{1/(d+1)}g(v).
 \tag{CCT2.3}
\]

It is positive on the interior, continuous and zero on the velocity
boundary, and independent of x. It satisfies

\[
 (T W)\det(-D_v^2W)
   =m g(v)^{-d-1}\ge m>M.                            \tag{CCT2.4}
\]

If Gamma-W had positive maximum, that maximum would occur at an interior
spatial and velocity point with positive time, because Gamma is zero on
the stated boundary and initially while W>=0 there. At this maximum,
Gamma_x=0, D_v^2 Gamma<=D_v^2 W, and Gamma_t>=W_t.
The last inequality holds also at the top time face by the left
derivative test. Thus T Gamma>=T W>0 and
-D_v^2 Gamma>=-D_v^2 W>0. Monotonicity of determinant on positive
definite matrices then implies Q_Gamma>=Q_W>M, a contradiction.
Therefore Gamma<=W. Let eta decrease to zero and m decrease to M,
including M=0, to obtain CCT2.1.

No smoothness at the velocity boundary is used: the barrier's Hessian
may diverge there, but a positive maximum of Gamma-W occurs strictly
inside. For a source bound holding only essentially, an additional
continuity/essential-supremum argument would need to be stated; the
present lemma uses its displayed pointwise supremum.

## Remaining geometric obligation

These two results locate, without closing, the integrability question:
L^(d+1) and weak-L^(d+1) are too weak, both for Q and for its central
velocity integral J, while L-infinity of Q suffices in the smooth class.
The positive bound above is not asserted with L-infinity of J in place
of L-infinity of Q. A finite exponent q>d+1, a suitable endpoint Lorentz norm,
or a mixed bound that also uses a source supremum remains open here.
Any such result must still be connected to the actual nonsmooth least
envelope and to an off-contact-vanishing nonlocal curvature quantity
before it can advance the exact target.
