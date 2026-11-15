# Complete fixed-time lag trace and its true horizon faces

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **LFT**, version 1.
Status: exact auxiliary identities and a positive horizon-cutoff estimate;
independent audit requested. No estimate of the remaining native spatial
flux or of RKR10 is claimed.

This executes the previous checkpoint's requested change to fixed
physical time and varying lag. It does avoid differentiating the merely
measurable coefficient. It also retains a genuine conditional transport
flux. For the unweighted risk, combining the lag identity with the
original physical law returns exactly the original source/endpoint
ledger. The calculation therefore identifies where an independent
estimate must enter; it does not provide that estimate by telescoping.

## 1. The actual confined likelihood and fixed-label convention

Fix a physical time t and its finite original latent measure
mu_t(dX,dV,dI,dZ), where I is an immutable bit and Z is the independent
Gaussian sample used in IRA. Take the actual native sender ground g,
the IRA terminal weight k(W)=exp(-<W>^beta), 0<beta<1, and output
weight h=1, as in IAG. Let A>=1 be fixed and structural. For
0<tau<=H, with tau_*>eH, put

    a=A tau,                 z=log(tau_*/tau)>1,
    W=(F-X-epsilon Z)/tau,   y=W-V,
    K_a(y)=int_a^infinity p_b(y) db/b,
    Kcal_(t,tau)(zeta,F)=g(V)k(W)K_a(y)/(z tau^d).       (LFT1)

The Gaussian floor epsilon>=0 is fixed while tau varies. The exact
stable density p_b and the full infinite reference-age kernel are
unchanged. In particular no receiving tail is truncated. Fix ONE
measurable latent label Q_t(zeta) with lambda<=Q_t<=Lambda. It may
depend measurably on t, but mu_t and Q_t are held fixed during each
lag derivative. There is no derivative of Q_t in any lag formula.

Use the same unweighted output posterior throughout:

    p=int Kcal dmu_t,       n=int I Kcal dmu_t,  u=n/p,
    v_q=int Q Kcal dmu_t,   w_q=int IQ Kcal dmu_t,
    c=(w_q-u v_q)/p=Cov(I,Q | F),
    R=int p u(1-u) dF,
    J_Q=int [(1-2u)w_q+u^2 v_q] dF.

Thus lambda R<=J_Q<=Lambda R. Define the unnormalized lower face and
its complete weighted test by

    ell_a(zeta,F)=g(V)k(W)p_a(y)/tau^d,
    Psi_Q(zeta,F)=Q(I-u)^2-2c(F)(I-u),
    L_a=int ell_a(I-u)^2 dmu_t dF,
    H_Q=int ell_a Psi_Q dmu_t dF.                       (LFT2)

The name H_Q here denotes this lower-face TEST; it is not IAG's
positive age-bulk kernel H_a(y). The factor 1/z is absent from ell_a,
L_a and H_Q. For Q=1, c=0 and H_1=L_a.

All statements are first on a finite positive lag interval. The
confined likelihood has finite mass and finite W moments there.
The relative first output derivatives of K_a(y)k(W) are bounded on
such an interval, uniformly in the latent state. Consequently p,n,
v_q,w_q and their first derivatives are integrable, their conditional
ratios are legitimate, and the calculations below follow by cutoffs
and dominated convergence. The original g also has bounded |V|g(V),
which is sufficient for the V flux below. No zero-floor uniform
derivative estimate is inferred from these facts.

## 2. Exact kernel trace: positive deletion plus ballistic transport

At fixed F and fixed latent state, partial_tau W=-W/tau. Moreover

    partial_a K_a=-p_a/a,          a'=A.

Differentiating the Jacobian, normalization, lower age, K_a(y), and
terminal k(W), with all five contributions retained, gives

    partial_tau Kcal
      =Kcal/(tau z)-ell_a/(tau z)-div_F(W Kcal).          (LFT3)

Indeed div_F W=d/tau. The divergence in (LFT3) contains both the
Jacobian contribution and the F derivatives of K_a and k. It is not
zero after integration against the latent-dependent Bayes loss.
It also has no factor A: A/(A tau)=1/tau in the lower-age term.

For a latent vector field U, let

    T_Q[U]=int Kcal U.dot grad_F Psi_Q dmu_t dF.          (LFT4)

Only U=W, U=V, and U=y are used below. Differentiating J_Q in all four
moments gives partial derivatives

    dJ/dp=2u c,   dJ/dn=-2c,
    dJ/dv_q=u^2,  dJ/dw_q=1-2u.

Multiplying each moment equation from (LFT3) by its corresponding
derivative and integrating by parts proves the COMPLETE lag identity

    partial_tau J_Q
      =J_Q/(tau z)-H_Q/(tau z)+T_Q[W].                 (LFT5)

The normalization term is exactly J_Q/(tau z), because the extra
posterior-response term has zero conditional mean under Kcal.
The lower face includes the full response -2c(I-u), not only
Q(I-u)^2. The KDL bit inequality gives

    |Psi_Q|<=[Lambda+2(Lambda-lambda)](I-u)^2,
    |H_Q|<=[Lambda+2(Lambda-lambda)]L_a.                (LFT6)

Thus deletion is still controlled by the same lower face. The new
term relative to KDL's fixed-output, fixed-amplitude comparison is
the actual transport T_Q[W].

## 3. The flux is a conditional covariance, with a second response term

The explicit gradient of Psi_Q is

    grad_F Psi_Q
      =-2[Q(I-u)-c]grad_F u-2(I-u)grad_F c.

Therefore the exact flux can be written

    T_Q[U]=-2 int p {
        Cov(Q(I-u),U | F).dot grad_F u
          +Cov(I,U | F).dot grad_F c } dF.             (LFT7)

The two conditional covariances use the SAME full posterior. In
particular the second term cannot be dropped for a nonconstant
coefficient label. Adding any observed vector b(F) to U leaves the
right side unchanged: a common conservative output flow alone does
not change the integrated homogeneous bit-risk functional.

For Q=1 this reduces to

    T_1[U]=-2 int p Cov(I,U | F).dot grad_F u dF.        (LFT8)

The affine observation relation also gives, exactly,

    Cov(I,W | F)=-(1/tau)Cov(I,X+epsilon Z | F).        (LFT9)

The right side is a hidden-position covariance. It does not vanish
merely because the current is integrated over F. Integrability can
be understood via X+epsilon Z=F-tau W at each fixed output; no new
unconditional first moment of X is needed.

There is a useful alternate decomposition. IRA's full stable scaling
identity div_y(y K_a)=sigma p_a, followed by integration by parts in
y with the terminal k retained, yields

    T_Q[y]=-sigma H_Q/(tau z)-D_(k,Q)/tau,
    D_(k,Q)=int Kcal y.dot grad log k(W) Psi_Q dmu_t dF.
                                                               (LFT10)

Since W=V+y, (LFT5) is equivalently

    partial_tau J_Q
      =J_Q/(tau z)-(sigma+1)H_Q/(tau z)
                         -D_(k,Q)/tau+T_Q[V].          (LFT11)

For Q=1, D_(k,1) is precisely IRA/RKR's original signed D_k.
The identity moves the terminal reaction into a spatial transport
flux and a lag derivative. It does not attach a favorable sign to
that flux. In particular it does not erase the physical/output
ground mismatch in a separate marked-channel calculation.

## 4. The true horizon sides and fine face

Let t_0<T_-<T_+, choose 0<tau_f<T_--t_0, and assume H>=T_+-t_0.
Use the genuine horizon region

    Omega={ (t,tau): t>=t_0, tau>=tau_f,
                              T_-<=t+tau<=T_+ }.

For fixed t, its actual lag interval is

    max(tau_f,T_--t)<=tau<=T_+-t,
    t_0<=t<=T_+-tau_f.                                (LFT12)

Set omega(tau)=z(tau)exp(-c_0 tau), with c_0>=0 fixed. For any J_Q
define

    B_+[J_Q]=int_(t_0)^(T_+-tau_f)
                 omega(T_+-t)J_Q(t,T_+-t)dt,
    B_-[J_Q]=int_(t_0)^(T_--tau_f)
                 omega(T_--t)J_Q(t,T_--t)dt,
    F_fine[J_Q]=omega(tau_f)
                 int_(T_--tau_f)^(T_+-tau_f)J_Q(t,tau_f)dt.
                                                               (LFT13)

The first two quantities are the REAL upper and lower horizon
sides. The last is the requested fine-lag face. The t=t_0 point
has zero two-dimensional measure in this integration; no physical
initial-value premise is needed for the following fixed-t identity.

Since omega'/omega=-1/(tau z)-c_0, multiply (LFT5) by omega and
integrate its exact lag intervals. The result is

    int_Omega omega T_Q[W]
       =B_+[J_Q]-B_-[J_Q]-F_fine[J_Q]
           +c_0 int_Omega omega J_Q
           +int_Omega exp(-c_0 tau)H_Q/tau.            (LFT14)

This is valid even when Q_t and mu_t are merely measurable in t,
provided the finite-prefix integrals are finite. There has been
no physical-time integration by parts in Q_t. The two horizon
sides cannot be replaced by zero on the ground that the physical
population starts at t_0: their physical times vary over full
intervals and are usually strictly later than t_0.

## 5. A smooth horizon cutoff has a uniformly paid side cost

One can avoid selecting individual horizon endpoints by retaining
a fixed C^1 cutoff psi(T), compactly supported inside the allowed
horizon interval. Integrate over t>=t_0, tau>=tau_f, with
T=t+tau in that support. The exact version of (LFT14) is

    int omega psi(t+tau) T_Q[W]
       =-F_(fine,psi)[J_Q]
           +c_0 int omega psi J_Q
           +int exp(-c_0 tau)psi H_Q/tau
           -int omega psi'(t+tau)J_Q,

    F_(fine,psi)[J_Q]
       =omega(tau_f)int_(t_0)^infinity
                         psi(t+tau_f)J_Q(t,tau_f)dt.   (LFT15)

The sign of the psi' term follows by differentiating
omega(tau)psi(t+tau)J_Q at FIXED t. It is an actual horizon-side
term, not a derivative of Q_t. Compact support removes only the
outer geometric boundary; it does not remove this term.

Suppose the SAME experiment has the native fine budget over a
horizon interval containing supp psi,

    int_T int_(tau_f)^H R(T-tau,tau) d tau/tau dT <=B.
                                                               (LFT16)

Here B may be the established structural constant plus its actual
finite-prefix native error. Since J_Q<=Lambda R, the absolute
horizon-side cost satisfies

    |int omega psi' J_Q|
      <=Lambda ||psi'||_infinity
            sup_(tau_f<=tau<=H)[tau z(tau)e^(-c_0 tau)] B.
                                                               (LFT17)

This is a positive uniform estimate for the side term alone. If
only its portion tau<=delta is considered and z(delta)>=1, then
tau z(tau) increases on (0,delta], and that portion is at most

    Lambda ||psi'||_infinity delta log(tau_*/delta) B.  (LFT18)

Thus the true horizon-side cost is small on a fine-lag slab,
uniformly in the fine prefix. This uses the existing native fine
budget, not pointwise control at specially selected horizons.
A restriction to a slab adds its genuine coarse tau=delta face
to the full identity; (LFT18) is not permission to omit that face.
Neither (LFT17) nor (LFT18) estimates T_Q[W] or the deletion term.

## 6. Why Q=1 telescoping alone returns the original native ledger

This section uses the SAME actual original law and source as IRA.
Write r(t,tau)=R(t,tau), let S(t,tau) be its genuine product-birth
loss, and let J(t,tau) be its original complete reverse physical
jump current. Keeping tau fixed and evolving the original physical
law gives the exact Bayes-envelope identity

    partial_t r=S-J+T_1[V].                           (LFT19)

The physical transport is V, whereas the fixed-t lag transport is
W. Their difference is the reference y. The complete original
physical jumps move the ground and output exactly as in IRA11;
no surrogate output channel or re-fitted posterior is used in J.
Equation (LFT19) can equivalently be checked by subtracting the
known characteristic identity IRA14 from the fixed-t identity
(LFT5). It includes every source and physical receiving tail.

For the original population r(t_0,tau)=0. Integration of (LFT19)
at fixed tau over the SAME Omega yields

    int_Omega omega T_1[V]
       =B_+[r]-B_-[r]-int_Omega omega S
                                     +int_Omega omega J. (LFT20)

There is no fine face in this physical-time integration; it is
present in the lag integration (LFT14). Combining (LFT10),
(LFT14), and (LFT20) therefore gives exactly

    F_fine[r]
       =int_Omega omega S-int_Omega omega J
          +c_0 int_Omega omega r
          +(sigma+1)int_Omega e^(-c_0 tau)L_a/tau
          -int_Omega omega(-D_k/tau).                 (LFT21)

Both actual horizon sides cancel, while the desired fine face
remains. This is the original integrated IRA identity. The
calculation has not supplied a second dissipation estimate.

To see the consequence precisely, let RKR's retained physical
forms be denoted by D=c_sm D_sm+c_lg R_lg, and take a fixed C
large enough that the established physical estimate is

    J<=C r+(sigma+1)L_a/(2tau z)-D.

Define the nonnegative integrated physical slack

    Delta=int_Omega omega {
              C r+(sigma+1)L_a/(2tau z)-D-J }>=0.      (LFT22)

Choose c_0=C+C_2. The desired RKR10 signed reaction inequality
on this prefix is EXACTLY equivalent, by (LFT21), to

    F_fine[r]>=int_Omega omega S+Delta-E_native.       (LFT23)

Thus replacing D_k by a lag derivative and then evaluating the
remaining V flux using the exact physical law reproduces the
wanted lower estimate, including its physical slack. It does not
prove that estimate. A useful Q=1 approach must bound the V flux
independently, or retain some new signed inequality before making
the substitutions. No previously spent physical square can be
counted again as a new term from (LFT21).

This is a limitation of a specific identity-only argument, not an
impossibility theorem for a new native flux estimate. For general
Q_t, (LFT14)--(LFT18) remain valid; however (LFT19)--(LFT20) do NOT
extend just by inserting Q_t. Actual coefficient labels need not
be invariant under the original physical flow or have a time
derivative. Nor may infinitely many fixed-mark versions of J_Q
be summed against the infinite stable mark measure without a
separate summability argument.

## Exact sources, review scope, and next action

- IRA v1: `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`; matching audit
  `ebf58f6e42f316835b57dc2f2dcacd05c60f0fe0`.
- IAG v2: `307e76b86c07e61a57a6605420b1705007251734`; matching audit
  `5568692735338f803986ea9a4fbdfe170797b081`.
- KDL v1: `ddad2a3575cd977115c49c21f4d28d84acb76e8d`; matching audit
  `1d200d65714ebf488424fa360d217ffce54bec3b`.
- NGM v3: `696d0415be43bca3db472f8421ca84438e2e0abd`; matching audit
  `4e1e5cf7941dfb17732e71e53b34eb72f34d2243`.
- RKR v1: `bab46f6afa2c623590d1bcb012530cd2bbad71a4`; matching audit
  `3aedfdd56a0eb49c2e1f9948210f1e678dac43c0`.

These precise sources and written audits were read. The new kernel,
four-moment flux, horizon geometry, cutoff bound, and ledger
equivalence were derived here and checked algebraically by the
author. This is not a formal proof-assistant certificate. No full
target candidate has been produced.

Next concrete action: estimate T_1[V] independently under the native
same-field source/transport structure, retaining the exact full
receiving collision, or find a signed combination with the terminal
reaction that does not reduce to (LFT21). For marked amplitude
potentials, prove a genuinely summable channel decomposition before
using (LFT14) for infinitely many q_w. The original target remains
unresolved.
