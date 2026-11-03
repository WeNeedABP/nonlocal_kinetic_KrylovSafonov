# A posterior floor for genuine finite-variation populations on the original law

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: complete new auxiliary theorem; independent audit requested.
Root independently reconstructed the window accounting and the exact
stopped-BCM decomposition.

The recent-death argument extends to actual nonnegative path populations
with finite birth and death variation. The incoming weight at each
short window is measurable in its genuine history. Future changes of
that weight are retained as positive arrival and departure errors.
Births have an extra small factor because only the floor coefficient
is lost on their newly created mass. This gives a covariance floor
on almost all fine-copy outputs, uniformly in the BCM age parameter
when `sigma>=1`.

## FVP1. Original law and precise population hypothesis

Use the pure-jump kinetic law, full predictable increment-even
stable-comparable row, heavy observation kernel `g_ell`, and fixed
velocity weight `w(v)=(1+|v|^2)^(-1)` of WPD/RDP. The row may
depend on the actual history. No initial phase or velocity moment
is assumed.

Let `W_t>=0` be an adapted right-continuous finite-variation path
weight on `[0,T]`, with the actual pathwise decomposition

    W_t=W_0+A_t-D_t,                                      (FVP1)

where `A,D` are adapted increasing processes, `A_0=D_0=0`, and

    E W_0<infinity,       mathcal A=E A_T<infinity,
                         mathcal D=E D_T<infinity.

The positive and negative increments may occur at original
physical jumps, including source and death events. The weight is
not asserted to be a martingale, and the population is not treated
as a changed original-row law. All variables below are evaluated
on the SAME conservative original path, which continues after
any population death. A decomposition larger than the minimal
Jordan decomposition is allowed, provided its displayed costs
are retained.

Set

    rho_W(t,y)=E[W_t w(V_t) g_ell(y-X_t)]

and let `pi_W(t,y;dv)` be its normalized weighted velocity
posterior where `rho_W>0`. Its second moment is finite at almost
every output: `E W_t<=E W_0+mathcal A`, the fixed-scale kernel is
bounded, and `w|v|^2<=1`. Define `D_W` by the infimum of the clipped
one-dimensional squared losses over unit directions and centers,
as in RDP1.

Fix a positive-time buffer `[t_*,T]`. Use the same structural
small-copy range as RDP, including
`epsilon ell^(sigma/(1+sigma))<=t_*`. Define

    Psi=Psi_sigma(ell),
    Xi=ell^((2+sigma)/(1+sigma)).

Then for every Borel spacetime-output set `E` and every Borel
direction and center `e(t,y),b(t,y)`,

    Loss_W(E;e,b)
      >= c Psi int_E rho_W dt dy
                       - C ell mathcal D-C Xi mathcal A.   (FVP2)

In particular, for a structural `c0>0`,

    int_(D_W<c0 Psi) rho_W dt dy
       <= C [(ell/Psi)mathcal D+(Xi/Psi)mathcal A],          (FVP3)

and the actual posterior covariance obeys `Sigma_W>=c0 Psi Id`
outside this exceptional set. All constants are independent of
the size or oscillation rate of `W`; its genuine variation costs
are exactly the ones displayed.

## FVP2. One forcing window with the true moving population

For `ell^(1/(1+sigma))<=r<=r_*`, let `h_r=epsilon ell/r`
and `a_r=c ell r^(-1-sigma)`, with the structural constants of
WPD's single-threshold forcing-window estimate. They can be
chosen so that `0<a_r<=1`.

For a fixed terminal `(t,y)` and scalar velocity error, apply
that original-law estimate conditionally on the actual history
at `s=t-h_r`, multiply by its known nonnegative weight `W_s`,
and average. Truncating `W_s` first and then using monotone
convergence permits unbounded integrable incoming weights.
With `f_t=w(V_t)g_ell(y-X_t)` and
`J_t=1_(|e dot V_t-b|>a r)`, this gives

    E[W_s f_t J_t] >= a_r E[W_s f_t].                     (FVP4)

No future weight is put inside this conditional application.
Define the actual recent increments

    A_(s,t)=A_t-A_s,       D_(s,t)=D_t-D_s.

The exact pathwise identity `W_t=W_s+A_(s,t)-D_(s,t)` now yields

    E[W_t f_t J_t]
      >= E[W_s f_t J_t]-E[D_(s,t) f_t]
      >= a_r E[W_t f_t]-a_r E[A_(s,t)f_t]
                                -(1-a_r)E[D_(s,t)f_t]
      >= a_r rho_W(t,y)-a_r q_A,r(t,y)-q_D,r(t,y),          (FVP5)

where `q_A,r=E[A_(s,t)f_t]` and `q_D,r=E[D_(s,t)f_t]`.
Both errors are positive. In particular the birth error really
has coefficient `a_r`; it is not charged at the larger death
coefficient one. This is the reason for the improved birth power.

The constants in FVP4 are uniform in the direction and center.
Conditional versions and countable dense parameters give the
same statement for arbitrary Borel output-dependent choices.
The original row after `s` is unchanged throughout this calculation.

## FVP3. Finite variation and layer cake give the exact powers

Using `int g_ell=1` and `w<=1`, Tonelli gives

    int_(t_*)^T int q_A,r dy dt <= h_r E A_T,
    int_(t_*)^T int q_D,r dy dt <= h_r E D_T.               (FVP6)

For example, pathwise each increment of `A` at time `u` is counted
only for terminal times in `[u,u+h_r]`, of length at most `h_r`.
The same argument applies to continuous variation, jump variation,
and time atoms, including source-caused deaths. It never replaces
the actual terminal state by the state at the variation event.

Multiply FVP5 by `2a^2 r` and integrate over the threshold range.
The positive term gives `c Psi rho_W`, as in RDP. The total
death error is at most

    C mathcal D int r h_r dr <= C ell mathcal D.

The birth error is at most

    C mathcal A int r a_r h_r dr
      <= C ell^2 mathcal A
             int_(ell^(1/(1+sigma)))^(r_*) r^(-1-sigma) dr
      <= C ell^((2+sigma)/(1+sigma)) mathcal A.             (FVP7)

Clipped-loss layer cake and restriction to any Borel set `E`
prove FVP2. A measurable approximate minimizer over the countable
dense direction/center family gives FVP3 exactly as in RDP.
Finite weighted second moments then give the covariance conclusion.

The two ratios in FVP3 are explicitly

    ell/Psi = 1                           if sigma<1,
              1/log(1/ell)                 if sigma=1,
              ell^((sigma-1)/(sigma+1))    if sigma>1;

    Xi/Psi  = ell^(1/(1+sigma))            if sigma<1,
              ell^(1/2)/log(1/ell)         if sigma=1,
              ell^(sigma/(1+sigma))       if sigma>1.       (FVP8)

Thus positive births alone always have a vanishing exceptional
mass as the copy scale decreases. A finite death clock also has
vanishing exceptional mass when `sigma>=1`. No such conclusion
from the death variation alone is asserted when `sigma<1`.

## FVP4. Exact stopped BCM decomposition, uniformly in age

Take the genuine source count of deterministic compensator
`nu dt` and the seeded weight `Z_eta` from BCM. On the unchanged
original paths let

    Wmix_eta=1-eta+eta Z_eta,
    W_t=H_t Wmix_eta(t),             H_t=1_(t<tau).

For any genuine stop `tau`, this weight has the EXACT pathwise
decomposition FVP1, with

    W_0=H_0,
    A_t=(1/nu) sum_(source s<=t, s<tau) 1,
    D_t=int_0^t H_s Z_eta(s) ds
                +1_(0<tau<=t) Wmix_eta(tau-).             (FVP9)

Before death, a source increases `Wmix` by `1/nu`, while its
continuous decay is `-Z_eta dt`. At death its terminal population
weight is zero, so its net jump is `-Wmix(tau-)`. If the source
itself causes death, its simultaneous newborn is multiplied by
the zero surviving flag. It therefore contributes NO surviving
birth and is not included in the sum `s<tau`. This is exactly
the source-at-death cancellation in RFC/KCT, now at the pathwise
weight level. An initial death is included in `W_0=0` and is not
counted a second time in `D`.

The compensator gives `E A_T<=T`. Positivity and the exact balance
give the sharper death bound without a separate supremum estimate:

    E D_T=E W_0+E A_T-E W_T <= 1+T.                      (FVP10)

These costs are uniform in `eta`, the source rate, and the stop.
For an immutable initial color weight `zeta`, multiply FVP9 by
`zeta`. Then `mathcal A<=T pi` and `mathcal D<=(1+T)pi`, where
`pi=E zeta`. The proof uses its constant predictable compensator,
not independence of the color from the source history.

Consequently the ordinary stopped BCM mixture, separately for
both colors and for the total, has covariance at least `c Psi Id`
except on weighted spacetime-output mass at most

    C pi [(1+T) ell/Psi + T Xi/Psi].                       (FVP11)

For `sigma>=1` this tends to zero as `ell` decreases, UNIFORMLY
over all `0<eta<=1/2`. It improves the residual `eta T` in the
positive-mixture corollary SMP in that regime. For `sigma<1`,
SMP's separate `O(Pdeath+eta T)` estimate is more informative;
the two valid bounds may be combined by taking their minimum
after choosing a common smaller floor constant.

## FVP5. What this supplies, and the remaining interface

This is an actual population theorem. It applies to genuine
cohort births, fidelity/velocity deaths and the finite-clock
mixture through their explicit pathwise variations. It avoids
the prohibited inference that a moving posterior-age weight
retains the original conditional row.

The conclusion supplies velocity covariance on most fine-copy
outputs. Its floor still vanishes with `ell`; it does not imply
a positive covariance at zero observation noise. It also does
not control inverse observed density, a live posterior transport
residual, or the positive copy-heat term in EWR. The true source,
death and rectangle faces of KCT remain present.

## Exact dependencies

- WPD, `alternative_weighted_pointwise_decoder_all_dimensions.md`,
  `c465ab198d25b3592c4e65e8d1080c038608efbc`.
- RDP, `alternative_recent_death_stopped_posterior_floor.md`,
  `478d69dfa815241ead7a3dcee872d1626bc8653d`, with independent
  audit `db0c82b58fec930ef3068b1f6703dc3f58275ba5`.
- BCM, `alternative_finite_clock_broad_cohort_mixture.md`,
  `207d3b3f9874271190e66aa64703f9c5b06465f9`.
- KCT, `alternative_stopped_broad_mixture_copy_current_transfer.md`,
  `e2deac5b94b709d4e98cdf6826e0b44f1d364d1e`.
- SMP, `alternative_stopped_mixture_posterior_floor.md`,
  `744453e33900aa51ff0a9c1fe37d89575aa495df`.

The new content is the actual two-sided finite-variation identity
FVP5 and its distinct birth/death powers. All original full-row
forcing-window estimates remain those independently checked in WPD.
