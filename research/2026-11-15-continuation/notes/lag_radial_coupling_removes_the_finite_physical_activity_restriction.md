# Radial coupling removes finite physical activity for a finite phase library

Date: 2026-11-15 UTC. Author: `/root/lag_flux`.
Abbreviation: **MTS**, version 1.
Status: complete actual-law stability argument and a proper-class
extension of MTE/WPI; fresh independent audit requested.

The finite physical activity in MTE can be removed when its phase
library is finite. The required law passage is proved here. Individual
state Lipschitz constants enter only the approximation rate; they do
not enter the final uniform Fourier or small-ball estimate. No
stability result for an arbitrary state-measurable row is asserted.

## 1. A general full-mark stability lemma

Let q(t,x,v,w) be Borel, even in w, and satisfy on a fixed horizon [0,H]

```
0<lambda<=q<=Lambda,
|q(t,z,w)-q(t,z',w)|<=L |z-z'|.                         (MTS1)
```

Time and mark derivatives are not assumed. The phase variable is
z=(x,v). Use global transport X'=V and the complete stable measure
nu_sigma, with 0<sigma<2. For lambda<=a_0<=Lambda and 0<delta<1/2 put

```
q_delta(t,z,w)=a_0+1_(|w|>delta)[q(t,z,w)-a_0].          (MTS2)
```

Both rows have the same bounds and state Lipschitz constant. The full
small marks remain in q_delta, with their a_0 baseline. The entire
physical tail |w|>1 is unchanged as a function of the state.

There are canonical actual processes with these rows, coupled from the
same deterministic start, and a first unmatched large-proposal time
tau, such that uniformly in the starting time/state

```
E sup_(r<=H,r<tau)|Z_r-Z_(delta,r)|^2
                              <=C_(lambda,Lambda,L,H) delta^(2-sigma),
P(tau<=H)                    <=C_(lambda,Lambda,L,H) delta^gamma,
gamma=(2-sigma)/2>0.                                      (MTS3)
```

The constants also depend on d,sigma and the chosen normalization of
nu_sigma. In particular every bounded Lipschitz path functional F,
for the supremum phase metric on [0,H], satisfies

```
|E F(Z)-E F(Z_delta)|
 <=C (Lip(F)+||F||_infinity) delta^gamma.                  (MTS4)
```

For the spatial Fourier test at any fixed time this gives

```
|E exp(i k.X_t)-E exp(i k.X_(delta,t))|
                     <=C(1+|k|)delta^gamma,  0<=t<=H.    (MTS5)
```

This is a statement about the original even law, not a ground
transformation. In particular no hidden Student drift is present.

## 2. Exact small-physical-mark radial realization

Write the radial part of nu_sigma as a fixed constant times
`r^(-1-sigma)dr dtheta`. For an auxiliary mark xi=s theta define
R=R_q(t,z,s,theta) in (0,1) uniquely by

```
int_R^1 q(t,z,r theta)r^(-1-sigma)dr=s^(-sigma)/sigma,
F_q(t,z,xi)=R theta.                                      (MTS6)
```

The radial tail is continuous and strictly decreasing, diverges at zero,
and vanishes at one. It therefore has the indicated measurable inverse.
Its tail identity shows directly that F_q pushes nu_sigma(dxi) onto
`1_(|w|<1)q(t,z,w)nu_sigma(dw)`. The angular constant is the same on
both sides and cancels in MTS6.

Ellipticity gives the comparison

```
c min(s,1)<=R_q(t,z,s,theta)<=C min(s,1).                  (MTS7)
```

Evenness of q gives `F_q(t,z,-xi)=-F_q(t,z,xi)`. The compensated
Poisson integral of F_q over ALL auxiliary marks is square integrable,
since `int min(|xi|^2,1)nu_sigma(dxi)<infinity`. Its generator is exactly
the small physical compensated integral. Compensating the auxiliary
large marks adds no drift: their absolutely integrable F_q integral
is zero by oddness. The original physical small linear drift likewise
vanishes by paired evenness. All physical large marks are separately
retained as ordinary uncompensated jumps.

### State Lipschitz bound without mark derivatives

For two states, the two radial tails at a common radius R differ by
at most

```
(L/sigma)|z-z'|(R^(-sigma)-1).                            (MTS8)
```

The positive lower coefficient lambda controls the change of either
tail between two radii. For example, if R'<=R are the two inverse
radii, then

```
lambda [R'^(-sigma)-R^(-sigma)]
       <=L |z-z'| [R^(-sigma)-1].                         (MTS9)
```

Indeed evaluate the second tail at the first inverse radius and then
use its monotonicity. The inequality implies
`R-R'<=C L |z-z'| R` (with the trivial radius bound for large state
separation). Interchanging the roles of the states and using MTS7 gives

```
|F_q(t,z,xi)-F_q(t,z',xi)|
                   <=C L |z-z'| min(|xi|,1),
int |F_q(t,z,xi)-F_q(t,z',xi)|^2nu_sigma(dxi)
                   <=C L^2 |z-z'|^2.                    (MTS10)
```

All constants are uniform for q_delta. This proof uses only positive
radial tails and their state Lipschitz bound; it never differentiates a
merely measurable radial coefficient.

### Exact discrepancy of the two full small maps

For a fixed state, the tails of q and q_delta agree at EVERY radius
R>=delta. In particular their thresholds at R=delta agree exactly.
Whenever the inverse radius is at least delta, the two inverse maps
are identical. Otherwise BOTH physical inverse radii are below delta,
and the corresponding auxiliary radius satisfies `s<=C delta` by
MTS6 and ellipticity. Thus

```
F_q(t,z,xi)=F_(q_delta)(t,z,xi)  if |xi|>C delta,
|F_q(t,z,xi)-F_(q_delta)(t,z,xi)|<=C|xi| otherwise.
```

Consequently

```
sup_(t,z) int |F_q-F_(q_delta)|^2nu_sigma(dxi)
                              <=C delta^(2-sigma).       (MTS11)
```

The equality of the physical tails above delta is important. No
cutoff-uniform derivative of a discontinuous threshold amplitude is
being presumed.

## 3. Construct and couple the actual laws

Use a common auxiliary Poisson random measure for the two compensated
small maps. Between large proposals solve

```
dX_t=V_t dt,
dV_t=int F_q(t,Z_(t-),xi) compensated_N(dt,dxi),            (MTS12)
```

and the analogous equation with F_(q_delta). MTS7 and MTS10 give the
usual direct Picard construction: the Poisson isometry and maximal
inequality bound successive differences by an integral of their
previous squared suprema. Iteration, or contraction on short strips
followed by continuation, gives a unique adapted solution for the
fixed driver. The linear kinetic drift is included in that same
estimate. Joint measurability in time is enough for the predictable
integrands; no time modulus enters.

For physical |w|>1 use a common proposal measure of intensity
`Lambda nu_sigma(dw)dt`, with an independent uniform mark on [0,1].
Accept a proposal under a process exactly when its uniform mark is at
most `q(t,Z_(t-),w)/Lambda`. There are finitely many such proposals
on [0,H]. Interlacing them with MTS12 produces the complete actual
row. Each proposal increment is finite almost surely, so this
construction does not need a first or second moment of the physical
large tail. The same radial representation can be used to identify
the associated jump-kernel martingale problem; no different limit
generator is introduced.

Let tau be the first proposal accepted by exactly one process.
Before tau, every accepted large increment is the SAME w, and hence
cancels from the phase difference. In the small stochastic integral
use the exact decomposition

```
F_q(t,Z,xi)-F_(q_delta)(t,Z_delta,xi)
 =[F_q(t,Z,xi)-F_q(t,Z_delta,xi)]
  +[F_q(t,Z_delta,xi)-F_(q_delta)(t,Z_delta,xi)].             (MTS13)
```

MTS10 bounds the first part by the squared phase difference and MTS11
bounds the second by C delta^(2-sigma). The maximal inequality and
Gronwall give the first assertion of MTS3, including the kinetic
position difference. It is independent of the number or size of
matched large proposals, because those increments cancel exactly.

At a large proposal the mismatch intensity before tau is

```
int_(|w|>1)|q(t,Z,w)-q(t,Z_delta,w)|nu_sigma(dw)
                                      <=C L |Z-Z_delta|.  (MTS14)
```

Integrate this actual intensity and use Cauchy--Schwarz and the first
part of MTS3. This proves its second assertion. A bounded Lipschitz
functional is paid by the coupled distance before mismatch and by
twice its sup norm afterward, proving MTS4--5. The comparison is
uniform over deterministic starting states even though their velocities
may be arbitrarily large; only the DIFFERENCE is estimated.

## 4. Apply the lemma to every physical mark in MTE

In MTE keep a FINITE library xi_j,zeta_j and deterministic even
envelopes gamma_j with `sum_j gamma_j<=1`, but now drop the hypothesis
that their support has finite nu_sigma intensity. Allow arbitrary
complex even Borel a_j(t,w) with `|a_j|<=gamma_j`, and set

```
q=a_0+epsilon_* Re sum_j a_j(t,w)
               exp(i[xi_j.x+(zeta_j-t xi_j).v]),
0<=epsilon_*<a_0.                                       (MTS15)
```

Its state Lipschitz constant is bounded, on [0,H], by

```
L<=epsilon_* max_j (|xi_j|+sup_(0<=t<=H)|zeta_j-t xi_j|).
```

This follows from `sum_j|a_j|<=sum_j gamma_j<=1`; no finite mark
intensity or mark derivative is needed. Therefore MTS1 holds with
lambda=a_0-epsilon_* and Lambda=a_0+epsilon_*.

For q_delta use the truncated envelopes
`gamma_(j,delta)=gamma_j 1_(|w|>delta)`. Their common support has finite
stable intensity, so the already established MTE/WPI estimate applies
with constants independent of delta and of this individual L. The
canonical actual q_delta laws converge to the constructed actual q law
by MTS5 at every fixed Fourier frequency, uniformly in physical time.
An arbitrary finite signed initial measure can be integrated because
the coupling bound is uniform in its starting state.

Fatou, or the uniform fixed-frequency convergence directly, now gives

```
int_h^(2h)|Phi_q(t;k)|dt   <=C M (1+|k|)^(-gamma_*),
int_h^(2h)|Phi_q(t;k)|^2dt <=C M^2 (1+|k|)^(-gamma_*),     (MTS16)
```

with C,gamma_* depending ONLY on
`d,sigma,a_0,h,epsilon_*/a_0`, exactly as in WPI. The row-dependent
Lipschitz constant has disappeared from this conclusion: it was used
only to make an actual-law approximation for each fixed row. It is
not asserted uniform when the phase frequencies change.

For positive initial measures the same sinc/Fejer argument applied to
MTS16 gives

```
int_h^(2h) sup_x mu_t^X(B_r(x))^2dt <=C M^2 r^(gamma_*).   (MTS17)
```

This last step is performed on the limiting law's own Fourier transform.
It does not pass a supremum over balls through weak convergence, or
assume that ball boundaries carry zero mass. Kinetic rescaling is
unchanged because MTE's exact coefficient transformation preserves
the envelope sum and finite library.

## 5. Scope and provenance

MTS16--17 now cover the ENTIRE original stable mark space for a finite
MTE phase library, including arbitrary measurable mark dependence in
each coefficient and arbitrary bounded measurable time amplitudes.
Every physical receiving tail and all small marks remain in the law.
The restriction is the deterministic bounded Fourier-envelope
architecture, not finite physical activity.

An infinite library without its own state regularity and actual-law
stability is not included. Nor does this prove any estimate for a
general merely state-measurable comparable kernel. The conclusions
remain single-frequency decay and small-ball nonconcentration, without
a common frequency-block norm, arbitrary-set control, colored-law
overlap, or the requested unrestricted Holder theorem.

Exact inputs:

- MTE v1, `lag_fixed_positive_mark_envelopes_allow_arbitrary_time_coefficients.md`,
  **9fabdc59f96d7ca4a7ddca780af55255cd94c800**; independent extension
  audit **6eae2be2c055a5c14824ac42fea6e233e4a31dcc**.
- WPI v1, `alternate_whitney_reference_intervals_give_full_law_spatial_power_nonconcentration.md`,
  **2973016110a34394105d2222f94bbc72d4601e3b**.
- The radial-tail comparison principle also appears in the exact native
  NGB18--19 argument, **2c07b3240b5265ba83bfe59e03f373e114d57ef8**,
  and FCL v1, **c660ddcf041cbbd39a7383a1761c5e98a535857f**. Here it is
  proved for the simpler original-even row and for replacing small
  physical coefficients by a full stable baseline, rather than deleting
  those marks. FCL's fresh audit is
  **540c85143c4e219538c165671a4916a602a68ec5**.

The all-mark extension and its coupling proof were derived by
`/root/lag_flux` after `/root` required a genuine stability argument
before removing finite activity. Fixed window ends 2026-11-16
00:37:22 UTC, from 2026-11-15 14:37:22 UTC.
