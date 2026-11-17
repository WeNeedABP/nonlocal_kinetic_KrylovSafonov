# The sharp normalized-regression collision clock and its literal source

Date: 2026-11-17 UTC. Author: /root/fourier_contrast.
Identifier: **NRC26**, version 1, frozen for independent audit.
Status: exact strengthened collision estimate, full source identity,
and fixed-observation zero-ridge legality. The third residual-pressure
transport and native source propagation remain OPEN.

This corrects a quantitative weakness in NVR26's displayed estimate:
its collision clock need not diverge as the covariance penalty tends
to zero. The exact residual square is bounded by the regression value
itself. The old 1/rho estimate is valid but unnecessarily weak.
No complete source or transport bound follows from this improvement.

## 1. Same actual objects and the exact residual comparison

Use the complete actual natural law, harmonic U in [0,1], raw Student
position observation, and current posterior moments of NVR26:

    Q=q_row g(v+w)/g(v) relative to
        nu_d(dw)=|w|^(-d-sigma)dw,
    lambda<=q_row<=Lambda, q_row(v,w)=q_row(v,-w),
    g=c<v>^(-d-sigma).

All receiving marks, the canonical drift and the true eta reset are
retained once. At the output y write

    u=E_y U, vbar=E_y V, Sigma=Cov_y(V),
    c=E_y[(U-u)(V-vbar)], r_y=Var_y U.

Take rho>=0, A=1+rho and zeta>0. The current covariance-normalized
regression has optimizer and value density

    D=A Sigma+zeta Id, b=D^(-1)c, a=u-b dot vbar,
    F=a+b dot V, e=U-F,
    p_y=r_y-c^T D^(-1)c,
    P=int m p_y dy.                                   (NRC1)

The functional minimized is exactly

    E e^2+rho int m b^T Sigma b+zeta int m|b|^2.

Set tilde_e=U-u-A b dot(V-vbar). Since c=D b,

    E_y tilde_e^2
         =r_y-A^2 b^T Sigma b-2A zeta|b|^2,

    p_y-E_y tilde_e^2
         =A(A-1)b^T Sigma b+(2A-1)zeta|b|^2 >=0.       (NRC2)

Thus

    BOX: E tilde_e^2<=P                               (NRC3)

for every rho>=0, uniformly in zeta. This is stronger than merely
bounding the residual by the raw-position risk. No conditional
covariance lower bound is required for NRC1--3.

The same identity holds at zeta=0 whenever the inverse/current
formulas are justified. Section 4 supplies that fixed-observation
justification for the actual laws in question.

## 2. Uniform full physical clock, including the actual reset once

NVR's exact COMPLETE reverse collision is

    C=2 E[tilde_e b dot L_Q V]-W_U
             +2 E[b dot Gamma_Q(U,V)]
             -A E[b^T Gamma_Q(V)b],                   (NRC4)

where W_U=E Gamma_Q U is the work of the same actual harmonic field.
No fresh-receiver work is inserted.

The full-row directional sector is
|b dot L_QV|^2<=C_L b^T Gamma_Q(V)b. The two ordinary Young
inequalities used in NVR give

    2|tilde_e b dot L_QV|
       <=(A/4)b^T Gamma_Q(V)b+(4C_L/A)tilde_e^2,

    2 b dot Gamma_Q(U,V)
       <=(A/2)b^T Gamma_Q(V)b+(2/A)Gamma_Q U.

Using NRC3 directly proves

    BOX:
    C <=(4C_L/A)P+(2/A-1)W_U
                        -(A/4)E[b^T Gamma_Q(V)b].     (NRC5)

The collision clock remains bounded as rho decreases to zero.
In particular at rho=0,

    C<=4C_L P+W_U-(1/4)E[b^T Gamma_Q(V)b].             (NRC6)

This is the same complete physical square and same actual work as
before. The actual constant reset is already included in Q. It
must not be added a second time as an external source.

NVR's weaker bound 4C_L P/rho remains correct for rho>0. Its stated
tradeoff that small rho NECESSARILY worsens the collision clock is
not needed: NRC2 gives the stronger uniform estimate. Any use of
rho-dependent scalar coercivity remains a separate issue.

## 3. Exact transport and the zero-penalty endpoint

The complete reverse transport from NVR remains

    T=2 int m [((rho Sigma+zeta Id)b) dot grad u]
         -2zeta int m sum_(j,i)b_j b_i partial_j vbar_i
         +2 int m sum_(j,i)Htilde_(j,i)partial_j b_i,

    Htilde_(j,i)=E_y[tilde_e(V-vbar)_j(V-vbar)_i].      (NRC7)

The first term is proportional to rho and zeta, but bounding it
uniformly may still require the actual conditional moments. NRC5
does not by itself control this term or the last pressure term.

At rho=zeta=0, under the fixed-observation inverse legality below,

    b=Sigma^(-1)c, e=U-u-b dot(V-vbar),
    R=E e^2=r_X-int m c^T Sigma^(-1)c,

    -dR/dt = T_0+C_0,
    T_0=2 int m sum_(j,i)
                E_y[e(V-vbar)_j(V-vbar)_i]partial_j b_i,
    C_0<=4C_L R+W_U-(1/4)E[b^T Gamma_Q(V)b].          (NRC8)

Thus the leading mean-transport terms disappear exactly at the
unpenalized endpoint, without a divergent collision clock. The
THIRD residual-pressure current T_0 remains explicit and unbounded
by the present argument. It cannot be discarded from NRC8.

The value still obeys 0<=R<=r_X, but there is no uniform comparison
R>=c r_X for arbitrary priors at this endpoint. Genuine product-birth
coarse values and same-prior quadratic face transfer are separate
facts and must retain their actual timing.

## 4. Fixed-observation inverse legality, including the birth edge

On an elapsed-time-buffered strip, MAL26 gives

    Sigma(t,y)>=c Phi_sigma(epsilon)Id

at every raw Student output of the same actual ordinary law. This
makes the zeta-down-to-zero currents legitimate at every FIXED
epsilon>0. In particular, for A>=1,

    |b|<=C Phi_sigma(epsilon)^(-1/2),
    |partial_j b|
           <=C epsilon^(-1)Phi_sigma(epsilon)^(-1/2). (NRC9)

Indeed Schur bounds |Sigma^(-1/2)c| by sqrt(Var_y U), the Student
score controls partial_j c in this same covariance metric, and
partial_j Sigma is bounded in quadratic form by
C epsilon^(-1)Sigma. The bounds are uniform in zeta>=0. The
actual third velocity moment pays all transport products; the
actual work and second moment pay the collision products.
Localizing and then using dominated convergence passes the exact
positive-ridge ledger to zero ridge. No limit epsilon-down-to-zero
is inferred.

For a genuine eta product birth, a weaker but sufficient floor

    Sigma(t,y)>=c epsilon Id                           (NRC10)

holds on the ENTIRE physical strip at fixed small epsilon, including
arbitrarily young ages. Here is a direct proof that avoids an initial
inverse gap.

Fix r_*=1/8 and h_*=c epsilon/r_*. Choose epsilon small so that
h_* r_*^(-sigma)<=c, with the small structural c of KCS/MAL.
For elapsed age at least h_*, the single-fixed-annulus argument
MAL Section 5 gives the pointwise c epsilon floor, in every sigma.

For elapsed age a<h_*, use the exact last->r_* decomposition starting
at the genuine birth. Every last-large component already has the
full KCS affine floor c r_*^2 because

    a r_*^(-sigma)<=c, a r_*/epsilon<=c.

The no-large component starts from the TRUE independent eta receiver.
For each initial x its baseline velocity weight is

    eta(v) k_epsilon(y-x-a v).

This weight has a fixed affine-variance floor: its ratio under any
velocity shift of size at most r_*/4 is bounded above and below,
because eta has bounded logarithmic gradient and a r_*/epsilon<=c.
Averaging affine squares over B(v,r_*/4), followed by Fubini, gives
c r_*^2 times the full baseline mass. This is the full-space version
of KCS's receiving-ball argument, with no exterior hole.

The killed small suffix preserves that affine floor using exactly
the positive-part/good-event argument of KCS; its output mass is
bounded above by the baseline mass times a uniform constant.
Integrate over the unchanged initial X distribution. The no-large
component and every last-large component then have the SAME
c r_*^2 affine floor, so their full mixture does too. This proves
NRC10 at young ages as well, since epsilon<=1. At the birth itself
the conditional velocity covariance is exactly Sigma_eta.

This early-edge argument does not require a Student tail exponent
below a velocity-moment threshold: only small-segment scaled
moments enter its likelihood ratios. The global second/third actual
moments are still retained for the covariance and current integrals.

The same c epsilon floor passes to positive mixtures of genuine
eta-product continuations, including a seeded recent population:
every component has the same lower affine bound for every center.
This is only a fixed-epsilon inverse-legality statement. It does
not turn the recent law into an ordinary conservative law.

## 5. The literal external source and its extra covariance refit

For clarity, now let the CURRENT positive law nu have an additional
linear source

    (1/h)(B-nu),

where B is its actual declared parent/reset injection. Keep the same
harmonic field and the same current optimizer. This term is distinct
from the TRUE reset already in Q. The native recent construction has
B=Pi of the original ordinary parent, not Pi of nu.

At each output use current conditional mean vbar_nu and define the
current source-loss test

    ell_nu(U,V)
       =(U-a-b dot V)^2
          +rho[b dot(V-vbar_nu)]^2+zeta|b|^2.         (NRC11)

The derivative of m Sigma under a linear variation of the law is
the centered second-moment test (V-vbar_nu) tensor(V-vbar_nu).
The optimizer envelope therefore gives the exact REVERSE source

    S_(nu,B)
       =(1/h)[P_nu-int ell_nu dB].                   (NRC12)

There is no differentiation of the optimizer inside this source.
The observation kernel is included in the integral over B and the
output variable. Formula NRC12 is homogeneous and applies to the
actual unnormalized component masses as well.

Let m_B,u_B,vbar_B,Sigma_B be B's own output moments, let
(a_B,b_B) be its own optimizer, and put D_B=A Sigma_B+zeta Id.
Expanding the quadratic at B gives

    int ell_nu dB
       =P_B+J_B(a,b)
          +rho int m_B[b dot(vbar_B-vbar_nu)]^2dy,    (NRC13)

where the exact nonnegative own-value refit is

    J_B(a,b)=int m_B {
          (a+b dot vbar_B-u_B)^2
              +(b-b_B)^T D_B(b-b_B)}dy.              (NRC14)

The additional nonnegative term in NRC13 comes from using the
CURRENT covariance center in the source derivative. It is not
absorbed into a silently re-centered penalty.

Consequently the COMPLETE reverse ledger is

    -dP_nu/dt=T_nu+C_nu
       +(1/h)[P_nu-P_B-J_B
                  -rho int m_B(b dot(vbar_B-vbar_nu))^2].        (NRC15)

At rho=zeta=0 this reduces to the literal familiar term
(P_nu-P_B-J_B)/h. For original immutable I and a genuine product
injection B=Pi mu, one has P_B(I)=r_X(mu), since I is conditionally
independent of the fresh eta velocity given raw noisy X.
It is NOT r_X(nu) unless the declared parent really is nu.

Thus the native old-parent contribution remains. No source sign
has been proved by the improved collision clock or the inverse
floor. If parameters or the observation width move in physical
time, their separate derivative terms must also be added to NRC15.

## 6. Provenance and remaining action

NVR26 v1,
`notes/root_covariance_normalized_velocity_regression_and_exact_pressure_gate.md`,
blob `9076534d2c74641282dcd294fae3d4d1a6f0c625`,
was reread in full. Its complete collision and transport identities
are retained. NRC2 is the exact stronger comparison overlooked by
the weaker raw-risk estimate used in its displayed clock.

MAL26 v1, `4bd95f84378fc3ca3fcc761321a4869808fe7cfd`,
and provenance-only v2 `339fb2fb8f461747a991a78c011f0af2b1660066`,
supply the every-output covariance floor and the single-annulus
argument used for the fixed-epsilon inverse endpoint.
KCS26 v2, `0122ccf44a308c0f833da3ceb8aa4bbbf0fd6cf9`,
supplies the complete killed-small-segment and receiving-variance
proofs. The short product-birth edge above extends those same
arguments and is written explicitly.

The author found NRC2 while testing MAL in the remaining normalized
regression pressure gate. Native independently checked the rho=0
collision endpoint and is recording its own quantitative immutable-bit
coarse coercivity in ZAF26. That separate value estimate does not
pay the source or T_0 in NRC8.

The concrete remaining obligation is to bound the SAME third
residual-pressure current, together with the literal old-parent
source in a recent formulation, with legal observation and physical
endpoints. Removing an unnecessary 1/rho factor is useful but does
not resolve that obligation or the unrestricted target.

Storage: GitHub blob only during the execution-server outage.
Parent owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
