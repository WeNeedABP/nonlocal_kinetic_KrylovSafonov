# Large-mark killing preserves the relative gap: exact cohort pressure and scaling

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: new auxiliary killed-cohort extension and exact affine pressure
calculation; independent audit requested. The relative killing source is
paid on its TRUE receiving state. The resulting natural-scale pressure
estimate is sharp for fresh cohorts and does not itself remove spatial
observation noise.

Complete inputs read:

- `duality_density_weighted_adaptive_deficit.md`, blob
  `57e9e47ff52ad02ae0ad31d81cbf8d525e0978fd`, and its independent
  audit `../audits/challenge_audit_density_weighted_adaptive_deficit.md`,
  blob `effe4c64a1e547537b6a49a33dab396a96b3efe3`;
- `duality_raw_position_density_weighted_gap.md`, blob
  `1cc36f4d05e436ae240cd07092f0a5e73a20cf4c`, audited in
  `../audits/challenge_audit_raw_position_density_weighted_gap.md`,
  blob `f309740cca195f6ebc0b654ce0bf31365443d348`;
- `root_moving_forecast_density_power_bound.md`, blob
  `cc6ab22c6c96a8f65c7b07a3d7188a8a9ca15f06`;
- PWI, `../../legacy-root/notes/2026-10-27a/projected_weighted_compensated_integrability_20261027a.md`,
  blob `1d762b3b0f152ea96e8d4ef8a0125599f144223c`;
- FPI, `../../2026-11-15-continuation/notes/alternate_affine_compensated_integrability_from_exact_fiber_spread.md`,
  blob `33dc01e04581a0e1cd37b03fe72d82fba0ddb18b`.

The older LME26 logarithmic moment entropy and QUD26 noise-band
calculation were also read in full. They retain a separate zero-noise
boundary/third-pressure obligation. The calculation below does not
remove that obligation by rescaling the same finite-moment estimate.

## 1. A genuine no-large-mark cohort

Let `(X,V)` be an existing original conservative kinetic law with
`X'=V`, no extra velocity drift or continuous martingale, and predictable
increment-even multiplier `lambda<=k_t(w)<=Lambda` against
`nu(dw)=|w|^(-d-sigma)dw`, `0<sigma<2`. Fix a birth time s and retain
any finite positive past cohort of mass M. Its law need not be Markov.

Fix an observation age h>0, write `epsilon=h^(1/sigma)`, and let

    r_*=R epsilon,
    tau=first original mark after s with |w|>r_*,
    mu_t^A=E[1_(t<tau)delta_(X_t,V_t)],    s<=t<=s+h.   (K1)

The expectation includes the cohort mass M. The path is the SAME
original path; it has simply acquired an honest alive record. No law
conditioned on the future event tau>s+h is substituted for it.
The killing intensity is

    kappa_t=int_(|w|>r_*)k_t(w)nu(dw)
              <=Lambda |S^(d-1)|r_*^(-sigma)/sigma.   (K2)

In particular the surviving mass is positive at every finite time:
`M_A(t)>=M exp[-C Lambda R^(-sigma)(t-s)/h]`.

For bounded smooth tests there are TWO equivalent exact forward
representations of this same alive law:

    (i) full original generator, minus the true postjump exit measure;
    (ii) generator restricted to |w|<=r_*, minus kappa times
         the pre-kill sending measure.                         (K3)

In (i), the exit measure acts on a test phi as

    <phi,e_t>=E[1_(t<tau)int_(|w|>r_*)
                             phi(X_t,V_t+w)k_t(w)nu(dw)].       (K4)

The full large-mark generator contributes phi(receiver)-phi(sender);
subtracting (K4) leaves minus phi(sender), proving (ii). We use (i)
for bounded nonlinear observation tests and (ii) for unbounded moment
tests whose full-tail terms would separately be undefined. This is
an algebraic equality for the same law, not a transfer of estimates
between different dynamics.

## 2. The exact density-weighted killing debit

Use q=2 in the weighted adaptive deficit. For the fixed observation
scale take

    m=epsilon^(-2), delta=Lh epsilon,
    c(t)=s+h-t, 0<=c<=h.                              (K5)

Thus `m epsilon^2=1` exactly. The scalar Gaussian/Bessel scaling makes
r0, W, C0 and F_delta fixed positive constants depending only on b.
For the current alive prior put

    rho(y)=int G_(delta^2)(y-X-cV)mu_t^A(dX,dV),
    R_p=int rho^p, p>=1,
    A_p(z)=int G_(delta^2)(y-X-cV)rho(y)^(p-1)dy,
    D_p^star=inf_eta int rho^p ell_eta.               (K6)

Let d_p[mu;eta] be the exact first variation W5 of the weighted note.
Its nonnegativity and the bounded scalar ratio give, uniformly in
every Borel normal field,

    0<=d_p(z)<=C_(b,p) C0 A_p(z).                    (K7)

For example use W5 and
`|u_y(V)|<=q C0+a C0 r0`, with `0<=ell<=F_delta`.
No small-scale logarithm is needed because m epsilon squared is fixed.
The Bessel parameter is fixed DURING this physical-time comparison;
there is no moving-m derivative.

For every fixed original mark w, Gaussian translation and Holder give

    int A_p(z+(0,w))mu_t^A(dz)
       =int rho(y)^(p-1)rho(y-cw)dy<=R_p.            (K8)

At p=1 this is just the surviving mass. Apply (K7)--(K8) at the literal
receivers in (K4), before replacing the original row by its upper bound:

    0<=<d_p,e_t>
       <=C_(d,sigma,b,p) C0 Lambda R^(-sigma)R_p/h.  (K9)

This is a RELATIVE density-power debit. It does not replace the exit
test by its global maximum times the unconditional killed mass.

The weighted instantaneous collision theorem and the same finite-min
source chain rule therefore give

    (D_p^star)'>=h^(-1)[(nu_p-C_K Lambda R^(-sigma))C0 R_p
                                           -B_p D_p^star].    (K10)

The true exit term in the density-power derivative is
`-<p A_p,e_t><=0`. It is favorable for its UPPER relative bound.
The full original generator estimate consequently gives

    R_p'<=A_p^rate R_p/h,
    A_p^rate=C_(d,sigma)p Lambda L^(-sigma).          (K11)

The notation A_p^rate distinguishes this numerical constant from
the source test A_p(z). Choose a structural

    R>=R_*=max{1,(2 C_K Lambda/nu_p)^(1/sigma)}.      (K12)

Then z=D_p^star/(F_delta R_p) obeys

    z'>=h^(-1)[nu_p/2-(B_p+A_p^rate)z].             (K13)

After the full age h, its terminal ordinary-position observation has
the positive relative gap

    z(s+h)>=gamma_p^A
       :=(nu_p/2)[1-exp(-(B_p+A_p^rate))]/(B_p+A_p^rate)>0. (K14)

The same scalar geometric conversion gives the corresponding
rho^p-weighted truncated all-normal posterior spread for the ALIVE
population itself. Its own density, mass and posterior occur in every
formula. No comparison to the full conservative posterior is needed.

### Chain-rule and restart scope

At fixed h,R the negative exit measure has finite time-integrated TV.
In the same-history small-mark approximants, take the omitted radius
less than r_* and keep the original alive event unchanged. The true
exit test is then evaluated at the approximating source plus the
actual exit mark. Fixed-scale bounded continuous source tests and
their paired derivative bounds justify the limit, exactly as in the
audited finite-min argument. Positive interpolation remains legitimate
for unequal positive masses; surviving mass stays bounded away from
zero on the finite interval by (K2). The uniform source bound (K9)
holds for each endpoint-selected normal field. This proves (K10),
rather than assuming a conservative theorem on a killed law.

The argument also works after any later past restart, with the same
large-mark cutoff. If the observation age is h_0<=h, its epsilon_0 is
h_0^(1/sigma), so r_*/epsilon_0>=R. The normalized killing debit is
no larger than in (K9). In particular one may use one fixed age h/2
and one fixed spatial blur of order h epsilon throughout the final
half of the original cohort's interval.

## 3. Actual rescaled moments, including a sixth moment

Suppose the birth velocity lies within distance epsilon of one fixed
center v_*. This can be achieved for any incoming law by a countable
PAST velocity-cell decomposition; no terminal selection is involved.
Write `U_t=V_t-v_*`. On the alive event,

    V_t-V_s=int_s^t int_(|w|<=r_*)w(N-k_l(w)nu(dw)dl). (K15)

The martingale on the right may be defined on the entire original
history even after death. On the alive event it equals the required
increment; its predictable row still has the original upper bound.
The usual jump-martingale moment inequality therefore gives, for
every even integer j>=2,

    E sup_(s<=t<=s+h)|M_t^small|^j
       <=C_(d,sigma,j)[(Lambda h r_*^(2-sigma))^(j/2)
                                      +Lambda h r_*^(j-sigma)]
       <=C_(d,sigma,j,Lambda,R)epsilon^j.             (K16)

Increment evenness removes the symmetric annular drift, including
when r_*>1. The estimate concerns path DIFFERENCES and does not
assume an original full-tail velocity moment. Adding the bounded
birth offset yields

    sup_t E[1_(t<tau)|U_t|^j]<=C_R M epsilon^j,
                                         j=2,4,6.   (K17)

These are moments of the actual positive alive population. They
may be divided by its surviving mass using (K2), at the declared
structural R. They are not moments of a future-conditioned process
whose compensator has been silently kept unchanged.

## 4. The same-law moment matrix with affine divergence bounds

Pass to the fixed Galilean frame `xi=X-(t-s)v_*`, whose live velocity
is U. Form the time-retaining positive tensor on s<t<s+h,

    Mmat=dt int (1,U) tensor (1,U)mu_t^A(dxi,dU),     (K18)

and extend it by zero outside that time interval. By (K17) it is a
finite matrix measure. For its mass and momentum rows use (K3)(ii):
the truncated even generator annihilates 1 and each U_j. Hence

    (Div Mmat)_j
       =birth_j-terminal_j
           -dt E[1_(t<tau)kappa_t a_j(U_t)delta_(xi_t)],
    a_0=1, a_j=U_j.                                  (K19)

The terminal measure is the true surviving endpoint. Killing appears
at its pre-kill sending state because the full large-mark receiver
was exactly canceled in (K3). No divergent large-tail first moment
is split off in this moment identity.

Let D_j be the TV of row j's divergence. Mass balance gives

    D_0<=2M,
    D_j<=C_R M epsilon,                 j=1,...,d.   (K20)

For the second bound use the initial velocity-cell bound, (K17) at
the terminal face, and (K2) in the integrated killing term. All
constants are structural at the fixed R. These are sharper than
replacing every row by the largest mass-row bound.

FPI's affine form of the sourced Serre theorem says

    int (det Mmat)^(1/d)
                        <=C_d(product_(j=0)^d D_j)^(1/d),

in its determinant-density convention. After spatial Gaussian
convolution, row divergence TV cannot increase. If rho_delta and
C_delta denote the current alive spatial density and its ORIGINAL
conditional velocity covariance, the conclusion is

    int_s^(s+h) int rho_delta^((d+1)/d)
                                (det C_delta)^(1/d) dxi dt
                                  <=C_R epsilon M^((d+1)/d).  (K21)

This applies for every fixed positive spatial observation width.
No velocity ground is needed because the honest cohort already has
finite second moments. The external compensated-integrability theorem
and its affine transformation are inherited exactly from PWI/FPI;
they are not reproved by a formal determinant manipulation here.

## 5. What the new relative gap adds to this tensor

Take `p_*=(d+1)/d`, let the observation age be h/2, and use its
single-focus killed gap at each t in [s+h/2,s+h]. Its epsilon_0 is
`2^(-1/sigma)epsilon` and its fixed spatial blur is
`delta=L(h/2)^(1+1/sigma)`, comparable to h epsilon. The surviving
population at time t-h/2 is a legitimate past restart and the same
cutoff r_* is still valid. Thus its posterior truncated risk satisfies

    int rho_delta^p_* Risk_(epsilon_0)
                             >=kappa_* int rho_delta^p_*.      (K22)

Conditional moments are finite by (K17). On every output fiber,

    lambda_min(C_delta)>=epsilon_0^2 Risk_(epsilon_0),
    (det C_delta)^(1/d)>=lambda_min(C_delta).          (K23)

The first inequality follows by choosing each conditional mean as
the center in the truncated risk. Combining (K21)--(K23),

    int_(s+h/2)^(s+h) int rho_delta^((d+1)/d)
                             <=C_R epsilon^(-1)M^((d+1)/d).    (K24)

The factor epsilon^(-1), rather than epsilon^(-2), uses the exact
affine row bounds (K20). The density-weighted gap pays the pressure
on the SAME high-density carrier, so no ordinary-mass bad set or
unproved negative covariance moment is inserted in this step.

## 6. Exact critical scaling: a fresh-cohort bound is not unsmoothing

The loss in (K24) cannot be removed for this class of fresh cohorts.
Take the actual constant-row stable law from a point birth, kill its
marks larger than R epsilon, and set h=epsilon^sigma. Under

    t=s+h tau, x=h epsilon xi, v=epsilon u,

the entire killed process has an epsilon-independent law: its small
marks have radius R and its killing rate is the fixed constant
`lambda |S^(d-1)|R^(-sigma)/sigma` in tau time. For a spatial Gaussian
of width `delta=kappa h epsilon`, its positive observed density has
the exact form

    rho_delta(s+h tau,x)
       =M(h epsilon)^(-d)rho_hat_kappa(tau,x/(h epsilon)).

The normalized profile is bounded, has strictly positive surviving
mass, and is independent of epsilon. Therefore

    int_(s+h/2)^(s+h) int rho_delta^p dx dt
       =C_(R,kappa,p) M^p h(h epsilon)^(-d(p-1)),
    0<C_(R,kappa,p)<infinity.                         (K25)

At p=p_* this is EXACTLY a positive constant times M^p epsilon^(-1).
The example satisfies the relative killed gap, finite rescaled sixth
moments, and the exact moment-source identities. It is a calibration
of the fresh-cohort estimate, not a counterexample to the target or
to regularity of a single law at a fixed positive age.

Adding a probability time mollifier of width h and a spatial mollifier
of width h epsilon merely applies an epsilon-independent convolution
to this normalized profile. The same Jacobian in (K25) remains.
Likewise, summing independent unit-mass estimates over order h^(-1)
fresh cohorts on a unit physical interval returns

    h^(-1)epsilon^(-1)=epsilon^(-1-sigma)
                                      comparable to delta^(-1),

the elementary Gaussian smoothing power at p_*. Such a sum has paid
order h^(-1) birth faces; those faces cannot be declared a bounded
conservative source. A recent population with normalized birth rate
must retain exactly that derivative/source cost.

Thus small/large splitting DOES solve the finite-moment and relative
exit-source interfaces at the same natural scale. It does NOT create
an exponent gain by itself. A uniform unsmoothing argument needs a
signed relation between successive ages, a shared long-lived current,
or another estimate that improves on the sharp fresh-birth scaling.
The bounded rescaled moment entropy and a spacetime blur alone do
not supply that relation.
