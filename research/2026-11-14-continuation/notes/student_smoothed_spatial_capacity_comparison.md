# A uniform row comparison for Student-smoothed spatial rewards

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **SSC**, version 1.
Status: proved narrower projected-capacity comparison; independent audit
requested. The cost depends polynomially on the fixed spatial blur.
No unblurred native-decoder transfer is asserted.

## 1. A full-tail natural velocity moment

Keep the native ground g(v)=epsilon_0 c< v >^(-d-sigma), and any
actual natural law with original-even row 0<lambda_0<=q<=Lambda_0.
The canonical natural drift is retained through the paired formula

    L_Q H(v)=(1/2)int q(v,w)D_gH(v,w)nu(dw).

For every 0<p<d+2sigma, put H_p(v)=<v>^p. Then

    L_Q H_p(v)<=C_p H_p(v).                            (SSC1)

This estimate is uniform in all phase/time dependence of q.

For |w|<=1, the bounded relative first and second derivatives of
g and H_p give |D_gH_p(v,w)|<=C_p H_p(v)|w|^2. This pays the
complete paired small part. For |w|>1 discard only negative
receiving differences. If <v+w><=C<v>, the positive difference is
at most C_p H_p(v), and the full natural large rate is uniformly
bounded by NLA12. In the remaining receiving region |u|>=C<v>,
with u=v+w, the positive part is bounded by

    C g(v)^(-1) int_(|u|>=C<v>)
              |u|^(p-2d-2sigma)du
       <=C <v>^(p-sigma)<=C H_p(v).

The integral is finite precisely in the stated range p<d+2sigma.
No first moment of an uncompensated original stable row is assumed.
Localized Dynkin, the retained receiving overshoots, Gronwall, and
Fatou therefore give

    E_(s,x,v) H_p(V_t)<=e^(C_p(t-s))H_p(v).             (SSC2)

In particular the genuine natural product receiver
eta(v) proportional to <v>^(-2(d+sigma)) has these same moments.
From a start (S,x,V_S) with V_S drawn from eta, independently of
the initial spatial point and immutable label, SSC2 is uniformly
bounded after averaging V_S. All later rows may be predictable
and may depend on the entire available history, subject to the
stated original-even structural bounds.

## 2. A positive spatial convolution has a polynomial shift ratio

Choose 0<beta<2sigma and set m=d+beta>1. Define the spatial
Student probability kernel

    rho_epsilon(y)=c_(d,beta) epsilon^beta
                      (epsilon^2+|y|^2)^(-m/2),
    0<epsilon<=1.

For every y,z,

    C_m^(-1)(1+|z|/epsilon)^(-m)rho_epsilon(y)
       <=rho_epsilon(y-z)
       <=C_m(1+|z|/epsilon)^m rho_epsilon(y).           (SSC3)

This follows directly from the triangle inequality for
sqrt(epsilon^2+|.|^2), in both directions. Consequently for any
nonnegative spatial reward e(t,x) and e_epsilon=rho_epsilon*_x e,

    C_m^(-1)(1+|z|/epsilon)^(-m)e_epsilon(t,x)
       <=e_epsilon(t,x+z)
       <=C_m(1+|z|/epsilon)^m e_epsilon(t,x).           (SSC4)

Only positivity is used. The reward need not be continuous.

## 3. Comparison from the same genuine product source

Fix a bounded future horizon T_*. SSC2 and
X_t-x=int_S^t V_r dr imply, by Holder in time since m>1,

    sup_(S<=t<=T_*) E_(S,x,eta)|X_t-x|^m<=C_* .        (SSC5)

The constant is independent of x and of the allowed row or control.
It is essential here that the same initial product velocity law is
averaged before the comparison; no conditional fiber is divided by
a small mass and no uniform bound for an arbitrary initial v is used.

Applying SSC4 and SSC5 gives the upper bound below. For the lower
bound choose one structural R with P(|X_t-x|<=R)>=1/2, uniformly,
and use SSC4 on that actual event. Thus

    c_* epsilon^m e_epsilon(t,x)
       <=E_(S,x,eta)^Q e_epsilon(t,X_t)
       <=C_* epsilon^(-m)e_epsilon(t,x).               (SSC6)

This is valid for every actual law with the same structural bounds,
not only for laws inside the original small Bellman control ball.

Let mu(dS,dx,di)eta(dv) be the SAME genuine initial tagged source,
and keep its physical birth coordinate S. Assume the fixed weight
a(t)>=0, int a=1, is supported later than all these births and
before T_*. Define

    R_epsilon(e)=int mu(dS,dx,di)int a(t)e_epsilon(t,x)dt.

For every allowed law starting from this same source,

    c_* epsilon^m R_epsilon(e)
       <=E int a(t)e_epsilon(t,X_t)dt
       <=C_* epsilon^(-m)R_epsilon(e).                 (SSC7)

The argument applies to each immutable tag separately, or to the
full finite source without any normalization. Integration of the
conditional estimates, rather than conditioning on future survival,
is the only source operation used.

## 4. A genuine narrower capacity theorem

Use NPR's nonempty controlled families P_r and P_R with common
structural bounds and the same product source. They need not have
the same coefficient center for this paragraph. Equation SSC7 gives

    V_R(e_epsilon)
          <=C_* epsilon^(-2m)V_r(e_epsilon).           (SSC8)

In particular the Student-smoothed spatial occupation capacities

    Cap_r^epsilon(E)=V_r(rho_epsilon*_x 1_E)

obey the same linear comparison for every Borel spacetime-spatial
set E. This proves a fixed-blur projected comparison uniformly over
arbitrary allowed row contrast. It is not a velocity-density or
outgoing-projection theorem; physical time is retained throughout.

## 5. Exact limitation for nonlinear native radius renewal

The native input bounds V_r(e), where e is the ORIGINAL sharp
spatial decoder's own bit loss. It does not presently bound
V_r(e_epsilon) at a fixed positive spatial blur. Velocity smoothing
and the dynamic-average estimates do not supply that missing
spatial convolution estimate.

In particular SSC8 cannot be applied with V_r(e) on its right.
Writing the exact triangle comparison produces

    V_R(e)<=C_*epsilon^(-2m)
                    [V_r(e)+V_r(|e_epsilon-e|)]
                    +V_R(|e_epsilon-e|).              (SSC9)

The two blur terms and the amplification of the first are explicit.
A merely small unquantified blur, or convergence at each fixed native
classical stage, does not permit the required uniform choice of
epsilon. The polynomial cost also grows exponentially with the
logarithmic fine range; it is not the structural current clock in
PRC-C/RKP. No optimization silently removes that cost.

The useful positive conclusion is SSC1--8. A route to the unblurred
capacity comparison would need additional SAME-law spatial blur
control or a different argument whose coefficient comparison stays
uniform as epsilon decreases. This is the same substantive spatial
interface exposed by OCS, now stated directly for the fixed future
reward and the control-radius problem.

Exact source interfaces:

- NPR v1, `84b245884b664fa526b8b8aeb2058770025486d3`.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`,
  for the exact natural row, full large-rate bound, and product source.
- OCS, `ca2f405f463a79a1a3baffe4ecb7025e8e4f5184`,
  for the already recorded distinction between blurred spatial
  overlap and the missing same-law spatial smoothing upper bound.

