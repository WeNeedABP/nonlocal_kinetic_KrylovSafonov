# Bounded forecast penalties: linear source cost, low-height contact confinement, and full receiving gaps

Date: 19 November 2026 UTC. Authors: `/root` (bounded-penalty proposal)
and `/root/kinetic_mollification` (derivation and source-law scope).
Status: auxiliary regularisation/source lemma; independent audit requested.
No unrestricted Holder resolution or relative-cohort closure is asserted.

## 1. Prior route check and the changed mechanism

Repository searches for bounded, capped and saturating penalties found
no matching bounded velocity-plateau forecast construction in the saved
default-branch record. This is a targeted search, not a novelty claim.
The complete earlier FVE source was read:
`research/2026-11-09-signed-current/notes/focal_velocity_envelopes_preserve_one_sided_pucci.md`,
blob `822fc2352e80403f49c38a1b2f6f0076c3ea2be9`.
FVE already proves focal inf/sup Pucci inheritance with the coercive
subcritical penalty `epsilon[(1+|v|^2)^(p/2)-1]`, p<min(1,sigma), and
full-tail source `C epsilon p`. Its contact radius depends on the
coercive growth and can be exponential in 1/p.

The present penalty is bounded. It gives linear amplitude cost with
a freely specified velocity scale R, but only LOW envelope values
force compact contacts. Every source application is therefore stopped
at an honest low-height/source exit. Global coercive attainment is
not claimed.

The output smoothing and nonsmooth source passage use the already
written fractional forecast-envelope note, blob
`8656e692efbd152d4abcb2d2dcd347924ab1819a`, and SCM32 at
`b4c68977385d1d6a635f03053c869feba41cf9d7`.

## 2. A fixed explicit bounded penalty and its complete stable action

Let

    Phi(z)=1-exp(-|z|^2),
    c_*=Phi(e/2)=1-exp(-1/4)>0                     (|e|=1).

Then `0<=Phi<1`, Phi(0)=0, Phi>=c_* off B_(1/2), and its Euclidean
Hessian has operator norm at most two. Indeed its tangential
eigenvalues are `2exp(-|z|^2)` and its radial eigenvalue is
`(2-4|z|^2)exp(-|z|^2)`, whose absolute value is at most two.
Consequently, for every z,w,

    |delta_w^2 Phi(z)|<=2 min(|w|^2,1).               (B1)

The first bound follows by the centered second-derivative integral,
and the second by 0<=Phi<=1. For `P(v)=b Phi((v-v0)/R)`, b,R>0,

    sup_v int |delta_w^2 P(v)|nu(dw)
      <=2|S^(d-1)| b R^(-sigma)
                                 [1/(2-sigma)+1/sigma].        (B2)

This includes the full receiving tail. It is linear in b for every
fixed order 0<sigma<2; no p parameter or hidden amplitude power is
present.

## 3. Low-height contacts exist even without global coercivity

Suppose the original classical field g is nonnegative and, initially
for a bounded-field formulation, `0<=g<=1`. Let

    U(t,y)=inf_(a,v) [g(t,a-c(t)v,v)+|y-a|^2/(2delta)
                                  +b Phi((v-v0)/R)],
    c(t)=T_*-t.                                      (B3)

The infimum is globally nonnegative and at most one. The quadratic
output comparison, using almost-minimizers when needed, still gives

    delta_e^2 U<=|e|^2/delta,
    |sqrt(U(t,y+e))-sqrt(U(t,y))|<=|e|/sqrt(2delta).   (B4)

Whenever `U(t,y)<bc_*`, a minimizing sequence eventually has objective
strictly below bc_*. Its velocities then lie in the fixed ball
`|v-v0|<R/2`, and its a coordinates lie in a fixed ball about y.
Classical continuity gives an attained minimum. Every minimizing
contact has the same velocity restriction. More precisely,

    b Phi((v*-v0)/R)<=U,
    |v*-v0|<=R sqrt[-log(1-U/b)]           if U<b.     (B5)

On a compact subset of this low-height strip the contacts are
uniformly compact, so the usual local time-Lipschitz envelope
argument applies. There is no assertion of global time-Lipschitzness
or attained contacts where U>=bc_*.

All contacts used for the equation must lie in its ORIGINAL source
region. For fixed v0,R,delta and a compact output gate this can be
verified directly from (B5) and the output offset bound. The equation
is not required at far receivers, but their actual g values remain
in every integral.

## 4. Full source inheritance and an integrable literal gap

Assume `(T+L_k)g<=s` at every eligible contact, with the original even
row in [lambda,Lambda]. At an active contact `(a*,v*)`, put
`x*=a*-cv*` and denote its unchanged output penalty by
`Q_*=|y-a*|^2/(2delta)`. At time differentiability points,

    partial_t U=Tg(t,x*,v*).

For the literal positive velocity receiver define

    G_w=g(t,x*,v*+w)+Q_*+P(v*+w)-U(t,y+cw)>=0.        (B6)

The simultaneous candidate `(a*+cw,v*+w)` has exactly the original
position x*. With `a_w=delta_(cw)^2 U`, `d_w=delta_w^2g(t,x*,v*)`
and `E_w=delta_w^2P(v*)`, the exact paired identity is

    a_w=d_w+E_w-G_w-G_(-w).                          (B7)

Unlike the p>sigma penalty, P is bounded. Thus the positive full
receiving gap `G_w+G_(-w)` is integrable on the large tail. At
Alexandrov output points it is also integrable on small marks by
(B7), original classical regularity and (B2). Its local L1 version
follows from semiconcavity/BV exactly as in the earlier source note.
No nonintegrable positive penalty and gap are subtracted after
separate integration.

With the original extremal interval this already gives

    partial_t U+P^-_c U<=s+C_(d,sigma)Lambda b R^(-sigma).
                                                               (B8)

With the widened minimizing row
`q_*=m-(Lambda/2)sign(a_w)`,
`m=(Lambda+lambda)/2`, its interval is
`[lambda/2,Lambda+lambda/2]`. The scalar calculation gives

    q_* a_w-k d_w
       <=-(lambda/4)(|a_w|+|d_w|)
          -(3lambda/4)[G_w+G_(-w)]
          +(Lambda+lambda/4)(E_w)_+.                 (B9)

To verify it, use `d=a+G-E`,
`(q_*-k)a<=-(lambda/2)|a|`, and
`-kG+kE<=-lambda G+Lambda E_+-lambda E_-`.
Then use `|d|<=|a|+G+E_++E_-`. The unused negative E_- term has
the favorable sign.

Thus the complete one-sided source inequality is

    partial_t U+P^-_wide U
       +(lambda/8)int(|a_w|+|d_w|)nu
       +(3lambda/8)int[G_w+G_(-w)]nu
      <=s+(Lambda/2+lambda/8)int(E_w)_+nu
      <=s+C_(d,sigma,lambda,Lambda)b R^(-sigma).      (B10)

This pays the FULL literal original receiving gap, beyond the
integrable signed reserve retained for the earlier unbounded
fractional penalty. It remains a source/contact statement, not an
identity with the physical process's hidden velocity.

## 5. Legal smoothing and the low-height stopping record

Let `V_eta=U*rho_eta`, where rho_eta is supported in
`|xi|/sqrt(2delta)<=eta`. The output geometry (B4) implies

    sqrt(U(t,y-xi))<=sqrt(V_eta(t,y))+2eta.             (B11)

For example, if `V_eta<=bc_*/16` and
`eta<=sqrt(bc_*)/8`, every shifted output used in the convolution
has U<=bc_*/4<bc_*. Its original contacts are therefore attained
and lie in the fixed velocity ball above. Choose the original source
buffer so that all these shifted contacts are valid.

Convolving (B10) on that buffered low strip retains its averaged
curvature and complete G reserves and adds precisely the SCM Jensen
debit. Its bound is

    C Lambda [c(t)^2/(2delta)]^(sigma/2)
                     eta^beta(V_eta+eta^2)^theta,
    beta=min(sigma,1-sigma/2),
    theta=(2-sigma-beta)/2.                           (B12)

The a.e.-time inequality extends to every output point after spatial
convolution, as in the frozen source proof. A smoothed-sign selector
adds its explicit finite `epsilon int min(|w|^kappa,1)nu` source,
with sigma<kappa<2. Alternatively the finite-annulus upper-core
construction in the own-envelope note gives an actual law with
explicit one-sided core/outer errors.

Construct the conservative row before stopping, and let tau be its
honest first exit from the low V_eta/source-valid region. It continues
unchanged after tau. Stopped Dynkin retains `V_eta(T wedge tau,Y_(T
wedge tau))`, including every jump overshoot. It gives

    E V_eta(T wedge tau,Y_(T wedge tau))
       +E int_0^(T wedge tau) averaged reserves dt
     <=birth+[s+C b R^(-sigma)]T+actual smoothing/sign/cut errors.
                                                               (B13)

All error parameters are chosen after the fixed b,R,delta,T and low
threshold. No second moment of the physical stable velocity is used.

## 6. Arbitrarily small source powers with shrinking low-contact radius

First isolate the source-free auxiliary case s=0, a genuine zero
anchor, and a globally source-valid output gate. Keep the honest
height stop at a fixed structural multiple `k_* b<bc_*/16`, and
choose the declared smoothing/sign/cut errors to be `o(bT R^(-sigma))`.
Its true exit height is at least k_* b. Equation (B13) therefore gives

    P(height exit before T)<=C T R^(-sigma)+o(T R^(-sigma)).
                                                               (B14)

On the surviving low history every true minimizing velocity is
within R/2 of v0. If another source-validity stop is present, its
actual loss must be added; (B14) does not estimate it automatically.

For every fixed finite P>1, choose

    R=T^a,         0<a<1/sigma,
    b=T^r,         r>P-1+a sigma.                    (B15)

Then the extra accumulated source is

    T b R^(-sigma)=T^(1+r-a sigma)=o(T^P),

while the low-height failure certificate tends to zero with power
`T^(1-a sigma)`, and the surviving contact radius tends to zero.
This supplies all-order convergence in probability through an honest
low-height stopping construction, without choosing p near sigma.
It is not a global velocity-moment estimate on dead or nonattained
high-level contacts.

The distinction from a relative rare-cohort estimate remains:
`1-a sigma<1`, so (B14) does not make the lost mass o(T^P) for P>1.
Reducing b alone improves the source but cancels out of the ratio of
that source to the low-height threshold proportional to b.

## 7. Raw native scaling has no artificial alpha-power loss

The bounded-field assumption is unnecessary for (B8)--(B10) when the
original nonnegative fields have the repository's subcritical growth
and all required full receiving integrals exist. Then U is bounded
above by the zero-penalty original competitor and has the same
subcritical output growth. The bounded P still makes its full gap
integrable. At a fixed classical stage, upper-row spare moments
justify the true-exit class-D passage, as in UGL. For applications
one must retain that growth and source-validity check.

In particular take the native original fields F_i,j, before capping,
with raw source `A0 alpha+o_j(alpha)` at fixed alpha. Use

    P_alpha(v)=alpha B Phi((v-v_i)/R),
    Q_alpha(y,a)=alpha |y-a|^2/(2delta),
    U_alpha=inf(F_i,j+Q_alpha+P_alpha).               (B16)

Dividing by alpha is exact. On `U_alpha<=alpha H` with `H<Bc_*`,
every contact has `|v-v_i|<R/2`. The original plus penalty source is

             alpha[A0+C B R^(-sigma)]+o_j(alpha).   (B17)

The full original-curvature and receiving-gap budgets have the same
raw alpha factor. Output smoothing and conditional-label Jensen
estimates are homogeneous under this simultaneous scaling: their
semiconcavity coefficient and heights both carry alpha, so they too
carry precisely one alpha factor. No `alpha^(sigma/p)` loss appears.

Equation (B17) still contains the original A0. Dividing a raw source
budget by the corresponding raw native gap also cancels alpha.
The lemma improves the regularisation mechanism and preserves full
receiving gaps; it does not make the native source-to-communication
comparison vanish by notation or normalization.
