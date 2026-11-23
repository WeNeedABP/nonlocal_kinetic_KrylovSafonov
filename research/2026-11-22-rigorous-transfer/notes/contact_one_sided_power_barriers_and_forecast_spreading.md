# One-sided power barriers, critical tails, and forecast spreading

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **PFS35-contact**.
Status: **proved auxiliary results; independent audit requested**.

This strengthens SRT35's critical receiving-tail conclusion to EACH
one-sided projection and gives an alternative analytic proof of the
already proved CTS35 terminal half-space statement. The new ingredient
is a smooth one-sided power that is a strict submartingale test for
every source-even stable row. No spatial density or common occupation
component is obtained.

Inputs and provenance:

- SRT35, `contact_full_stable_excursions_force_critical_receiver_tails.md`,
  exact `b756d2890b876011ef75842faa8b3a5f87ac85bf`, audit
  `cbbd64ae094af90f7d1d480016b00a209a69b831`;
- CTS35, `challenge_operational_clock_terminal_halfspace_spreading.md`,
  exact `a64ea57212d09783c5fa0f01cfb97ae128b88042`, audit
  `10e331e3cb04fbf34808cfa1fb18933e69283b77`.

The terminal-spreading theorem is credited to CTS. The proof below does
not replace its finite disjoint-annulus argument and uses full tails.

## 1. A universal one-sided power test

Fix `0<sigma<2` and `0<lambda<=Lambda`. In one dimension write

    L_k f(x)=(1/2) int [f(x+y)+f(x-y)-2f(x)]
                                      k(y)|y|^(-1-sigma)dy,
    k(y)=k(-y),       lambda<=k(y)<=Lambda.

There are `epsilon_0 in (0,min(sigma/2,1/2))` and `c,C>0`, depending
only on these parameters, with the following property. For every
`0<epsilon<=epsilon_0`, set `p=sigma-epsilon`. Let rho be a fixed smooth
nonnegative unit-mass function supported in `[0,1]`, positive on `(0,1)`
and flat at the endpoints, and define

    Phi_p(x)=int_0^1 rho(y) (x-y)_+^p dy.             (P1)

Then Phi_p is smooth, nonnegative, vanishes for `x<=0`, and

    Phi_p(x)<=x_+^p,
    L_k Phi_p(x)>= (c/epsilon)(1+|x|)^(-epsilon),
    |L_k Phi_p(x)|<=C/epsilon                         (P2)

for every x and every permitted row k. The constants may absorb lambda
and Lambda; their dependence remains structural.

### Proof before smoothing

For `f_p(x)=x_+^p` and `x>0`, scaling reduces the paired integral to
the increment profile at x=1. Its negative part has uniformly bounded
integral for `p in [sigma/2,sigma)`: near zero use its uniformly bounded
second derivative around 1; on a fixed middle annulus use boundedness;
and for sufficiently large marks the second difference is positive,
uniformly in that p range.

The positive tail has a pole of size `1/(sigma-p)`. More explicitly,
for sufficiently large y,

    (1+y)^p+(1-y)_+^p-2 >=c y^p,

so its integral over y above a fixed structural radius is at least
`c/(sigma-p)-C`. Weighting the positive and negative parts by lambda
and Lambda and taking epsilon_0 small yields

    L_k f_p(x)>=(c/epsilon) x^(-epsilon),    x>0.      (P3)

For `x<0`, the field vanishes at the source and all receiving increments
are nonnegative. A change of variables gives

    L_k f_p(x)>=lambda |x|^(-epsilon)
                  int_1^infinity (z-1)^p z^(-1-sigma)dz.

The last integral is `B(p+1,sigma-p)` and is bounded below by
`c/epsilon` uniformly in the same close-to-sigma range. This proves
P3 also for x<0, with `|x|` in place of x. At x=0 the unsmoothed
positive integral is infinite; smoothing removes that singularity.

The corresponding absolute paired integral is at most
`(C/epsilon)|x|^(-epsilon)` for x nonzero. Since epsilon_0<1,
this singularity is integrable against the smooth rho. For the frozen
source row k, Fubini therefore gives

    L_k Phi_p(x)=int rho(y) L_k f_p(x-y)dy.

Every translated test uses the SAME frozen k, so no coefficient
regularity is required. The lower bound follows from
`|x-y|<=1+|x|`. The upper bound uses
`sup_x int_0^1 rho(y)|x-y|^(-epsilon)dy<=C`, uniformly for
`epsilon<=epsilon_0`. This proves P2. Smoothness of Phi_p follows by
convolution in the distributional sense; its second derivative is
bounded, and it has only the subcritical growth `x_+^p` at infinity.

For a projected d-dimensional stable row, integrating out the
perpendicular variables gives a one-dimensional even kernel comparable
to `|y|^(-1-sigma)`, with structural modified bounds. Thus P2 applies
to `Phi_p(e.v-b)` for every unit vector e and finite b.

## 2. Both one-sided critical receiver moments are infinite

Let V and tau satisfy SRT35, with `0<E tau<infinity`. For a fixed unit
e and finite b, set `Z_s=e.V_s-b`. Apply stopped Dynkin to P1. Its
generator is bounded by `C/epsilon`, while SRT's maximal moment bound
at any exponent strictly between p and sigma justifies uniform
integrability of the stopped terminal tests. Hence

    E Phi_p(Z_tau)-Phi_p(Z_0)
      >=(c/epsilon) E int_0^tau (1+|Z_s|)^(-epsilon)ds. (P4)

Dominated convergence on the finite expected clock gives

    liminf_(epsilon->0)
       epsilon E[(e.V_tau-b)_+^(sigma-epsilon)]
                                            >=c E tau>0.     (P5)

Here the initial term times epsilon tends to zero, and `Phi_p<=x_+^p`.
If the positive sigma moment were finite, the left side of P5 would
vanish, a contradiction. Replacing e by -e proves

    E(e.V_tau-b)_+^sigma=infinity,
    E(b-e.V_tau)_+^sigma=infinity.                   (P6)

Thus every nontrivial finite-mean full stable excursion has critical
tails in BOTH directions of every projection, not merely an infinite
absolute critical moment. The conclusion does not assert a pointwise
tail asymptotic or a structural onset radius.

## 3. Forecast martingale under a paused physical clock

Use the exact operational model of CTS35:

    dt_u=a_u du,     dX_u=a_u V_u du,    0<=a_u<=1,
    t_U<=T,         E U<=C_*,
    |x_0|<=X_*,     |v_0|<=V_*.

The full velocity row is source-even between fixed positive bounds.
Actual stop receivers are retained, and `F={t_U<T}` is the premature
stop event. Define the vector forecast

    Z_u=X_u+(T-t_u)V_u.                              (P7)

The finite-variation transport terms cancel exactly, leaving

    dZ_u=(T-t_u)dV_u.

Its current stable symbol is therefore multiplied by
`(T-t_u)^sigma`; after the positive scalar mark change the remaining
row has the same stable comparability bounds. The clock

    H=E int_0^U (T-t_u)^sigma du <=T^sigma C_*        (P8)

is finite. The same stopped large/small-mark proof as SRT gives, for
each fixed `0<p_0<sigma`,

    E sup_(u<=U)|Z_u-Z_0|^p_0 <=C H^(p_0/sigma).    (P9)

This proof uses a predictable mark cutoff `|(T-t_u)w|<=R`, whose
symmetry again removes its truncation drift. It makes no assertion
about a fixed-time density of Z or X.

## 4. Alternative proof of CTS terminal half-space spreading

Fix a unit e and write `z_u=e.Z_u`. Apply P2 to `Phi_p(-z_u)`. The
same bounded-generator and subcritical-moment justification gives

    E Phi_p(-z_U)-Phi_p(-z_0)
      >=(c/epsilon) E int_0^U
          (T-t_u)^sigma (1+|z_u|)^(-epsilon)du.      (P10)

All source terms on the right are nonnegative. Hence auxiliary clock
may be dropped in favor of physical clock: replace du by `a_u du`.
On a completed path,

    int_0^U a_u(T-t_u)^sigma du=T^(sigma+1)/(sigma+1). (P11)

If `P(F)>=1/4`, the desired positive lower bound is immediate. Otherwise
P9 and the fixed initial bounds permit a structural R such that

    P(F^c and sup_(u<=U)|z_u|<=R)>=1/2.

Choose once and for all an epsilon in `(0,epsilon_0]`; it depends only
on the fixed structural parameters. Equations P10--11 then yield

    E Phi_p(-z_U)>=K/epsilon>0,                     (P12)

where K is a fixed positive constant. There is no negative initial
term to pay, since the initial Phi_p is nonnegative. One may use
`(1+R)^(-epsilon_0)` for the uniform lower bound in K.

Set `p'=sigma-epsilon/2`, so `p<p'<sigma`. On the event

    A=F union {t_U=T and e.X_U<0},

the payoff may be positive; outside A, completion gives `z_U=e.X_U>=0`
and therefore `Phi_p(-z_U)=0` exactly. By Holder and P9,

    E Phi_p(-z_U)
      <=E[|z_U|^p 1_A]
      <=[E |z_U|^p']^(p/p') P(A)^(1-p/p')
      <=C_fixed P(A)^(1-p/p').                     (P13)

Combining P12--13 proves a positive structural lower bound for P(A).
The opposite sign and translated half-spaces follow identically.
This is the same terminal-spreading conclusion as CTS35, now obtained
from a universal smooth one-sided Pucci barrier for the forecast.

The lower bound concerns completion or an explicitly charged failure.
It does not yield a density, a phase meeting, or spatial occupation
overlap. CTS's scalar order-reversal corollary can be invoked at its
already audited scope, but this proof adds no regularity to the
resulting meeting time.

## 5. Full-tail and target limitations

The positive pole in P3 uses all large marks and the power p arbitrarily
close to sigma. A finite outer truncation does not retain this universal
barrier. This alternative proof therefore has a stronger full-tail
implementation requirement than CTS's explicitly finite selected
annuli. All relevant tests have subcritical growth, so actual full
receivers are essential in their Dynkin identities.

These results improve the description of natural stable excursions
and provide a concise analytic explanation of half-space spreading.
They do not address arbitrary fine Borel spatial separation. The exact
kinetic Holder target, and the stronger same-time communication needed
by the native reduction, remain unresolved.
