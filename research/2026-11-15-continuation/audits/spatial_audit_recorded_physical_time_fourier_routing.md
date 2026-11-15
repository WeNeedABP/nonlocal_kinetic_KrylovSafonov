# Independent audit of recorded physical-time Fourier routing

Date: 2026-11-15 UTC. Reviewer: /root/spatial_trace.
Verdict: **CHECKED / NO_GAP_FOUND for the stated finite class.**

## Exact version and independence

Reviewed in full:
`../notes/alternate_recorded_physical_times_allow_timewise_fourier_routing.md`,
PTF v1, blob `8e9a5b77ad8741b2d02ae86656658b522e001d1e`.

The reviewer did not derive the physical-time recording mechanism or
its shifted first-clock reference. PTF discloses joint development by
/root and /root/independent_route. This review separately reconstructs
the new geometry, conditional reference, first-width debit, and power
sum. The reviewer previously independently audited WPI and reopened its
HTI input, and read the exact MTE extension. Inherited exact bindings:

- WPI `2973016110a34394105d2222f94bbc72d4601e3b`;
  fresh audit `f12d96b5b8c2bfdd863e2387b691e5891c1d4251`.
- HTI `0b8044d177f4f4d61410c673bde3827a345b3464`.
- DWG `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`.
- MTE `9fabdc59f96d7ca4a7ddca780af55255cd94c800`.

## 1. Original law and exact symbol

The timewise absolute coefficient sum gives a real original-even row
in [a_0-epsilon_*,a_0+epsilon_*]. Its perturbation is supported on ONE
finite-intensity physical set B. Removing the baseline B-jumps and
interlacing the actual bounded-intensity B-kernel constructs the law
even if the centers are merely Borel in time and have no uniform
frequency bound. The remaining complete stable baseline is retained.

The real-part decomposition gives two signed phases with factor 1/2.
Evenness removes the odd physical-mark symbol, and each complex symbol
is bounded by A_j(r,eta) formed from |a_j(r,w)|. These positive symbols
sum to at most |eta|^sigma. Consequently the ordinary bounded-perturbation
time-ordered expansion has the stated positive majorant and the exact
row-mass bound W_K<=a_0^(-K). No time derivative of a coefficient or
phase center enters this calculation.

## 2. Physical-time frequency formula

At observation time t the initial velocity frequency at physical time
r is (t-r)k. If an interaction at r_i adds e_i xi_j(r_i) to spatial
frequency and e_i zeta_j(r_i) to velocity frequency, adding
e_i[zeta_j(r_i)+r_i xi_j(r_i)] to Z and e_i xi_j(r_i) to S gives

    t k+Z_i-r_i(k+S_i)
       =t k+Z_(i-1)-r_i(k+S_(i-1))+e_i zeta_j(r_i).

This checks both shifts and proves PTF5 recursively. Between
interactions the physical-time slope is -(k+S_i). Once the physical
times and labels are recorded, S_i,Z_i are independent of the latent
external observation time. This is the new property missing from
an age-only history with arbitrary time-dependent centers.

After the first interaction, a wait s from recorded r_prev gives
eta=t k+Z-r_prev H+sH. Hence HTI applies with affine external-time
slope k. The next physical time r_new=r_prev-s is recorded output.
Routing by gamma_j(r_new,w)=|a_j(r_new,w)| and updating its phase
centers therefore adds no external-time weight inside a reference
Whitney leaf. The timewise sum bound, without time-independent
envelopes, is sufficient for this routing.

## 3. First-clock reference and exact width cost

Before the first interaction y=0,H=k, so its effective reference
radius is R_N=N^(1/(1+sigma)) and waiting scale
L_N=R_N^(-sigma)=N^(-sigma/(1+sigma)). Equal cells of [h,2h] can be
chosen with lengths between one half and one times min(h,L_N).

On a cell J=[a,b], the true physical time is r=t-s. The common
reference samples z with Q_(R_N) and sets r=b-z. On the true support,
z=s+(b-t), where 0<=b-t<=L_N. The reference mark factor is unchanged,
and the exponential waiting density has ratio

    Q_(R_N)(s,w)/Q_(R_N)(z,w)
       =exp[kappa R_N^sigma(b-t)]<=exp(kappa).

This proves the uniform first-step pointwise domination after HTI.
The change from waiting age to physical time has unit Jacobian.

Both laws route using the recorded r,w and retain 0<r<t. Given the
reference output, t is uniform on J intersect (r,infinity). The
restriction r>0 and the label/sign selection depend only on output.
If p is the retained fraction, its probability times the new inverse
width is p^(1-beta)|J|^(-beta). Integrating the reference and averaging
the equal first cells gives at most ell_0^(-beta)<=C_h L_N^(-beta).
No conditional-survival normalization is lost.

## 4. Later reference invariants and likelihood

All later physical times decrease below the recorded r_prev, and
every external t in the current reference interval is already larger
than r_prev. Thus subsequent retention r_new>0 is output-only; it
does not clip the external-time interval again. Conditional on the
selected Whitney leaf and complete output, the reference external
time remains uniform on that leaf.

WPI's uniform leaf-depth estimate consequently gives one factor
C_beta per later generation. The initial L_N^(-beta) cost is paid
ONCE, proving PTF13 rather than a frequency-dependent factor at every
step.

The likelihood is estimated on the joint space containing external
t. Conditional on t and the previous history, its next retained
first moment is at most one and it is bounded by D_* pointwise.
Therefore its pth moment is at most D_*^(p-1), and iteration proves
PTF14. The same output-dependent timewise routing is present in both
laws, so it cancels from the likelihood. The proof never claims a
uniform true external-time posterior.

## 5. Localization, suffix summation and power count

A free interval of length at least t/(K+1) exists in each order-K
simplex. On the interval after prefix j, the affine function is
t k+Z_j-rH_j. Affine norm equivalence controls its slope and intercept,
uniformly over physical locations r in [0,2h]. This gives PTF15 with
b_K>=b_(sigma,h)(K+1)^(-1-sigma).

The unused d_0 action is extracted before the simplex-piece condition
is dropped. The resulting factor depends only on t and the recorded
prefix. The older suffix then has the exact c-clock mass bound even
with time-dependent positive routing, since its symbol sum remains
at most |eta|^sigma. The remaining prefix is its actual retained
clock probability times c^(-j); together the factors are c^(-K).

For a fixed reference history, external t occurs in t k+Z_j with
nonzero slope norm N. Integrating its exponential over an interval
of width ell_j gives C b_K^(-1/sigma)/(N ell_j), truncated at one.
The beta power and PTF13 therefore give the frequency factor

    N^(-beta)L_N^(-beta)=N^(-beta/(1+sigma)).

Holder with the joint likelihood moment yields exactly
gamma=beta/[(1+sigma)p'] and the order polynomial written in PTF16.
The long first-gap case j=0 has the stronger baseline action and is
bounded by the same form with a harmless polynomial order factor.

Taking p' sufficiently large makes
(epsilon_*/c)(D_* C_beta)^(1/p')<1 at every fixed contrast reserve.
The all-order amplitude series therefore converges after integration
with the claimed positive power. The actual law contracts initial
total variation, so its characteristic function is bounded by M and
the L2-in-time single-frequency estimate follows from the L1 bound.

## 6. Small balls, rescaling and exact scope

The positive sinc/Fejer argument uses the limiting frequency estimate
on each frequency and costs N^(d-gamma) over a box of side N. Since
gamma<d, it yields the small-ball power with the same gamma. No spatial
density is used. Kinetic and Galilean changes evaluate the centers
at the rescaled physical time and add a unit scalar phase to a_j;
the timewise absolute sum and finite physical support are preserved.

The conclusion thus removes the fixed-center and fixed-envelope
requirements of MTE for this finite-library, finite-physical-activity
class. It remains restricted to a Fourier representation with the
timewise absolute coefficient sum at most one. It does not represent
every bounded state-dependent row in such a form, nor prove an
infinite-activity or infinite-library law passage.

The reference remains dependent on the observed frequency. The written
exclusions of a common frequency-block norm, arbitrary-set control,
colored overlap, bounded-data Holder smoothing and the unrestricted
target are accurate. No revision was required by this audit.
