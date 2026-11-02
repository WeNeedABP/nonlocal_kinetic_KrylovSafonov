# Clock bridges, source-age transfer and regular stress: assembly audit

Date: 2026-11-02. Auditor: /root.
Status: NO_GAP_FOUND in the precise auxiliary statements below.
The unrestricted Holder target remains unresolved.

Complete source texts independently reconstructed:

- SCF `rank_source_clock_future_factorization.md`, core
  `0f183d62ddc35960a776ce59ca4865f6508fcb90`, with the explicit
  unused-coin and reverse-left-limit clarifications in
  `00307c95ab64e61b39b086b073024c24a77422eb`.
- GCD `rank_general_clock_densities_and_source_age.md`, core
  `2275df5915a2cbc74a994e379f8c45489cb5fdb6`, with the source bridge
  calibration and marked-path ordering in
  `386d9853815bc88bb15283f6f843648ec6643a34`.
- FSC `direct_focal_spatial_clock_equation.md`,
  `2acc9d5adcf7e923eb6a5da433f0e0027e2dc920`.
- QEV `direct_regular_tag_flux_energy_vanishing.md`,
  `90baf18298a19d5c3dbbc59df5c0571e03172dc4`.
- RTS `current_regular_tag_stress_identification.md`,
  `504374b10e898d9c09f672803530fa7db929093d`.

These depend on the already audited EOS/ECI/AGT chain. All laws, source
marks and partner clocks are rebuilt from the same extreme replacement
law. This is not a transfer of a clock or bridge from an earlier law.

## 1. Future kernels at arbitrary continuous pressure clocks

Mixing inverse-level samples with increasing finite level bounds
produces a stopping measure equivalent to the entire finite expected
phase measure of a continuous clock. EOS compares the future kernels
of all these samples in the same actual filtration. Their positive
level densities need not be uniformly bounded below; equivalence of
null sets suffices. Bounded tests pass by the expected finite clock
mass. Countable determining classes identify entire future paths.

A bounded partner whole-path mark is first integrated against the
fixed independent marked partner law. Its conditional first-path
clock is still intrinsic in the first phase segment, bounded by a
constant times the unmarked clock. Thus its future kernel is the same
one on its phase support. Arbitrary first past tests and partner
whole-path tests give SCF's future independence, including singular
pressure. Applying it at both endpoints yields the future product.

Actual annular births are genuine stopping rules. Mixing their
indices gives the same source future kernel on their full postjump
phase source measure. It agrees with a pressure kernel only on the
phase component absolutely continuous with respect to that source.
The velocity-AC part of the regular off-endpoint law on a true source
annulus has this property; the rest is not declared dominated.

## 2. Continuous versus jump clocks

If a continuous clock has mean phase measure a beta_source, its
state-capped version and the actual source-jump clock with weights
a have equal mean measures and equal future-test expectations.
The future test uses increments strictly after the current source
jump. Conditional on the phase path, the finite annular jump coins
are independent; after an actual stopping index, the unrevealed coins
retain this law. This justifies the marked-future extension without
revealing coins prematurely in the physical filtration.

For C=A-B, with A continuous and B the source-jump clock,

 E C_r^2 = 2 E integral_(0,r] (C_r-C_t)dC_t
                         + E sum_(t<=r)(Delta B_t)^2.

The integral vanishes, but the jump-square term remains. Accordingly
the conclusion is a reverse compensator, not pathwise equality.
Left limits at physical time T-r give the right-continuous reverse
version; deterministic source-time atoms are absent.

For TWO intrinsic continuous L2 clocks with equal phase measures,
the same proof has no jump-square term. It gives indistinguishable
equality. State-capping a Radon--Nikodym derivative b consequently
gives the stronger pathwise identity dB=b(t,Z_t)dA relative to ANY
intrinsic continuous L2 reference clock. Positivity and L2 hold at
each cap, and monotone convergence removes it. Intrinsic increments
are essential; equal means of arbitrary adapted clocks are not enough.

## 3. Entire-path pressure bridges

Apply that continuous-clock RN identity to every bounded partner
whole-path mark. Its equality is pathwise, so an arbitrary first
whole marked-path functional may be multiplied afterwards. This
ordering is what extends future-only independence to entire histories.
Disintegration and symmetry then give the product of two clock
bridges conditional on the two physical phase endpoints.

On the regular anchored endpoint, ECI identifies this bridge with
the ordinary bridge. At off-graph or singular-pressure endpoints it
is its own pressure-clock bridge. Thus a bounded tag has a definite
Borel clock mean b_T(t,x,v), and a fixed-gap signed pressure secant
is the difference quotient of those two means. No continuity in v
of b_T has been proved. Full bridge factorization alone does not
remove the small-gap denominator.

## 4. Source-age transfer keeps the earlier source time

On the explicit source-overlap set, dividing the pressure clock by
its phase density and capping that density above and below produces
a continuous clock whose mean is the retained unit source measure.
At an earlier source time s, the receiving integral

 F_s=integral_(s,T] k(t-s) psi(t,Z_t)dD_t

is a future functional when D is an intrinsic receiving clock and
psi is a deterministic Borel state test. The source/clock future
identity and absolute Fubini give GCD12 exactly. The test may vary
with the age scale; absolute integrability and a defined Borel test
are still required. A distributional entropy derivative is not
automatically authorized by this formula.

Choosing D to be the same normalized clock gives a positive two-time
energy. Its diagonal is zero by continuity. The actual source-clock
bound pays pairs at separation <=h by C_n h^eta in its stated buffered
source and velocity scope. A sliding interval of width h contains
such a pair for at most h units of its starting point, proving the
factor 2 C_n h^(1+eta) in GCD15. This is positive energy, not signed
cancellation. The retained postjump selection need not preserve
even-mark cancellation.

For the additive source tag, its actual postjump source mean is the
ordinary pre-source mean plus 1/h. It is not the clock-bridge mean
at a generic pressure point. That difference is explicitly retained.

## 5. The spatial focal clock

Under the EXTRA available band 0<w0<=V-c<=w1, z=X-ct has a
bi-Lipschitz physical inverse with derivative 1/(V-c). The velocity
row in z-time is k/(V-c), retaining evenness and strict bounds
lambda/w1 and Lambda/w0. The actual source and all stopped exit
faces are unchanged as measures.

The partial spatial coordinate keeps the positive continuous BV
term dN; its weak current is the separate positive measure n.
Ordinary z occupation is equivalent to physical-time occupation
and therefore lies on the whole graph. The exact composition
dT(z,Y_z)=dz/W has no singular part, but cannot be expanded with
ambient derivatives on an unpaid singular occupation. Thus the
reparameterization removes degeneracy from the velocity noise while
retaining the singular spatial transport where it actually belongs.

## 6. Regular quadratic flux and stress

AGT applied to bounded truncations of V and V^2, with PWM tails,
proves that the full posterior variance S tends to zero under each
positive latent regular-root observation measure beta_e. The bounded
root velocity makes the comparison E[(V-u_root)^2] immediate.

For any |T|<=L, even a varying observation-dependent bounded tag,
the two-copy split at a separate gap kappa gives

 Cov(T,V)^2/S <=4 L^2 [ E(W^2 1_(|W|<=kappa))/E W^2
                                      +P(|W|>kappa) ].

Multiplication by beta_e<=sigma_e dy bounds the first part by the
full low-gap pressure mass. The second tends to zero because
P(|W|>kappa)<=2S/kappa^2. Take observation width to zero first and
then kappa to zero. This proves QEV's vanishing regular limit of
q j_T^2/D. Positive unselected-root decomposition, rather than a
nearby-time Borel carrier indicator, places any remaining energy
limit on singular pressure.

For nonnegative fixed-age unbounded source tags, T=T_L+R_L and
q j_R^2<=a_R p_R give a tail bound by 2 sigma_R after division by
1+a. HLS's pressure-tail payment permits the truncation limit.
Replacing 1+a by a is not justified.

RTS's stress limits follow from the exact identity
2 sigma_T=(p_T+a pi)/D and AGT's ordinary posterior trace:
p_T/D tends to b sigma and (p_T-a pi)/D tends to (b-a)sigma.
The centered velocity-relative vector uses
qj=E(TV)-a E V; its ordinary and regular pressure pieces tend to
zero by conditional-moment convergence and AGT. The q p_T/D term
is paid by the ordinary graph variance. The remaining vector is
b sigma(-u,1), with the stated velocity-weighted tag tails when T
is unbounded.

Its divergence still includes the derivative product grad u dot K_T.
Neither this finite stress nor QEV's q-weighted square can be divided
by q on the regular pressure carrier, where q vanishes. The signed
entropy pairing j partial_m log(1+a) therefore remains unpaid.
