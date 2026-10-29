# Actual phase-copy cascades pay a nonvanishing original reset energy

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new actual-law construction and energy obstruction, author
checked; independent reconstruction requested. No product/Riesz
density ansatz is used. The result concerns a deliberately sufficiently
separated cascade, not every fixed geometric or full-kernel hierarchy.

Exact dependencies:

* PTD, `trace_phase_tag_dense_spatial_foci.md`,
  `704b0db4d7aa88587ca787530eeca2bac9567e0b`.
* ELR, `trace_euclidean_lacunary_actual_response.md`,
  `c7cb2d56595cebb6512c6ebaa792b043c3a2597b`.
* FGC, `trace_fixed_gap_common_endpoint_carriers.md`,
  `7b035ac8d2e782fd063bed02d6cd797f69751171`.

## ACE1. Actual two-anchor laws with phase memory and dense spatial foci

Fix 0<sigma<2, 0<lambda<Lambda, a horizon T, two real positions
x_0,x_1, and ONE compactly supported receiving velocity probability
nu_0. Set P(I=i)=1/2 and

    Law((X_0,V_0) | I=i)=delta_(x_i) times nu_0.

Thus X_0=x_I, while V_0 is independent of I and has law nu_0.
The different x_i may be genuine distinct anchors. Fix a positive-length closed time interval
J contained in (0,T), and any countable set D of prescribed foci.

There is a sufficiently separated cosine-shell construction such
that the following all hold simultaneously:

1. The two raw signs give actual kinetic stable laws Q_0,Q_1, with
   the same fixed ellipticity constants and the stated initial laws.
2. After PTD's phase-carrier gluing they solve ONE Borel coefficient
   khat. Their branch label is readable from time and full phase
   in occupation. No independent latent-label coefficient is used
   after this gluing.
3. At every prescribed t_m after the initial time, their spatial
   distributions have disjoint Lebesgue-null carriers.
4. Their REAL spatial occupation densities on J have positive
   overlap, quantitatively

       m=int_J int min(rho_0(t,x),rho_1(t,x)) dx dt>0.   (ACE1.1)

Thus the spatial readout is exceptional in time; it cannot furnish
an immutable position-only label on J. More strongly, every common
field f(t,x,v) accurately predicting I along the source must pay a
fixed positive ORIGINAL velocity-jump energy, as proved below.

Here is the simultaneous choice, including its quantifiers. Let
rho_i^free be the spatial occupation of the additive stable kinetic
law from the i-th initial product law. Its density at every t>0 is
an integral of strictly positive stable spatial densities translated
by x_i+t v, so

    c_J=int_J int min(rho_0^free,rho_1^free) dx dt>0.

At step j, choose an ODD integer n_j arbitrarily large and put
M_j=n_j^(1/(1+sigma)). Require the minimum ratio M_j/M_(j-1)
to exceed the structural Q needed in PTD and FGC. Also pay ELR's
old-head and new-source thresholds for BOTH branch laws with error
budgets whose sums are less than c_J/8. The ELR thresholds precede
the new bounded block, so the chosen focal clock at this new scale
does not invalidate them. Assign each j to an infinite focus class
and then set the same sawtooth phase as PTD.

The raw cosine laws are well posed by CFU. ELR gives

    ||rho_i-rho_i^free||_(L1([0,T]xR))<c_J/8,

and therefore m>=3c_J/4 by the elementary Lipschitz inequality for
the minimum. PTD/FGC's proofs use only a lower bound Q on successive
ratios, not equality of those ratios. Their smooth-test comparisons
continue to work because all other fine marks lie below 2/Q and
all other coarse marks above Q in each band's coordinates. Their
martingale subsequences can still be chosen arbitrarily fast. Thus
the phase carriers, opposite focal spatial carriers, and later
common-kernel gluing hold for this adaptively separated version too.

The gluing changes no actual occupation of either branch and hence
preserves ACE1.1. The uniform finite-head spatial error bounds also
hold before taking the limit. Finite heads of the two signs have
different coefficients; no contrary claim is needed or made.

## ACE2. One fixed original annulus supplies an independent receiver

Both actual laws have a common finite beta-moment bound for
sup_(0<=t<=T)|V_t|, for some 0<beta<min(1,sigma). Choose one finite
R large enough that

    sum_i int_J Q_i(|V_t|>R/4)dt<=m/2.                 (ACE2.1)

Write rho_i^R(t,x) for the spatial density after restricting the
source to |V_t|<=R/4. It exists because this restricted measure is
dominated by the absolutely continuous spatial occupation. Then

    m_R=int_J int min(rho_0^R,rho_1^R) dx dt>=m/2>0.   (ACE2.2)

Take a fresh independent increment W with probability density

    r_R(w)=(1/(4R))1_([-3R,-R] union [R,3R])(w).

The original common generator has a fixed minorized channel

    gamma_R r_R(w)dw <= khat(t,z,w)|w|^(-1-sigma)dw,
    gamma_R=4 lambda 3^(-1-sigma)R^(-sigma)>0.          (ACE2.3)

This is an ORIGINAL annulus channel; no generator is replaced and
no time-dependent or label-dependent thinning rate is introduced.
The rate may be small, but it is fixed before any sharpness parameter
alpha tends to zero.

Define the receiving velocity set

    H_R=[5R/4,11R/4] union [-11R/4,-5R/4].

Its total length is 3R. For |v|<=R/4 and u in H_R, one has
r_R(u-v)=1/(4R). Thus the joint tagged receiver laws, with equal
branch probabilities and time retained, have densities a_i(t,x,u)
satisfying

    a_i(t,x,u)>=rho_i^R(t,x)/(8R)       on H_R.         (ACE2.4)

To justify the densities, disintegrate each phase occupation over its
absolutely continuous (t,x) marginal, then convolve its conditional
velocity measure with r_R. No phase density is assumed; indeed the
actual phase occupations constructed above are singular.

Integrating the minimum on this common receiving set gives

    int min(a_0,a_1) dt dx du >=3m_R/8.                (ACE2.5)

## ACE3. Every decoder pays positive original jump energy

For any Borel f with values in [0,1], let

    E_pre(f)=int_J E|f(t,X_t,V_t)-I|^2 dt,
    E_jump(f)=int_J E int
       |f(t,X_t,V_t+w)-f(t,X_t,V_t)|^2
                              khat(t,X_t,V_t,w)nu(dw) dt,
    nu(dw)=|w|^(-1-sigma)dw.

The squared Bayes risk of predicting the fair label from the
independent receiver (t,X_t,V_t+W) is

    int a_0 a_1/(a_0+a_1) dt dx du
                        >=(1/2)int min(a_0,a_1)>=3m_R/16. (ACE3.1)

The inequality applies to EVERY decoder f of that receiving state,
irrespective of its frequency, derivative size, correlated hierarchy,
or relation to a product ansatz. Apply

    |f_post-I|^2<=2|f_post-f_pre|^2+2|f_pre-I|^2

and use the original channel domination ACE2.3. One obtains

    E_jump(f)>=gamma_R[3m_R/32-E_pre(f)].              (ACE3.2)

In particular, any family f_alpha with E_pre(f_alpha)=O(alpha)
satisfies

    liminf_(alpha->0) E_jump(f_alpha)
                                    >=3 gamma_R m_R/32>0. (ACE3.3)

It cannot have the O(alpha) original jump-energy budget supplied by
the repository's sharp classical family. This is a positive energy
floor, not merely a failure of a posterior estimate.

The same argument applies uniformly to every paired finite head:
their real spatial occupations already satisfy the common free-law
error bound, and the velocity moment constants are independent of
the head size. One can choose R and a positive overlap lower bound
uniformly there. In that assertion the original energy is computed
with each branch's actual finite-head coefficient before averaging;
both dominate the same fixed receiver channel. No limit of receiver
densities or unproved jump-trace passage is used.

## ACE4. Why this matters, and the exact remaining scope

The phase-memory copier is real: its two branches can retain an
initial bit in full phase and expose opposite spatial codes at every
time in a prescribed dense set under one common Borel kernel. Yet
the actual real spatial occupations of this sufficiently separated
version overlap. A single fresh original receiver then forces the
uniform energy debt above, even for arbitrarily correlated decoders.

This explains concretely why a phase tag, or even dense spatial
endpoint tags, does not supply the solution-selected small-energy
spatial tag. The argument improves the earlier AFR obstruction in
scope: it uses the ACTUAL laws and any classifier, with no guessed
regular-envelope Riesz-product form.

It does not settle the fixed-Q cascade from PTD/FGC. ELR's adaptive
old-head modulus and summable spatial-response payments are additional
assumptions there. A candidate using persistent activity at every
radial scale, or exploiting a nonsummable correlated transfer, still
has to be analyzed. No unrestricted Holder conclusion or admissible
classical failure is asserted.
