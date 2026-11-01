# Independent audit of grouped HPS modes and a fixed-block product theorem

Date: 2026-11-01. Auditor: `/root/direct_route/audit_ock`.
Candidate: `direct_hps_grouped_mode_recurrence.md`, blob
`8953817add652ceabd73953aed254e3c39f247f3`.
Read in full: the inherited HPS and TIP sources and the current RTA
source cited by that candidate.

Verdict: **PASS for HGR1--5 with the stated hypotheses.** The candidate
now explicitly restricts its amplitudes to the RTA class, uses positive
nondegenerate bounded profiles, and formulates the subsequence selection
with actual L2 inner products. The single-phase recurrence, weak-star
extension, selected-subsequence LLN, nearby-mode beat suppression, and
arithmetic quotient Haar conclusion are valid. No singleton vertical
fiber or growing-block independence conclusion follows from them.

Section 6 below proves an additional fixed-block product theorem for
the superlacunary family. The fixed-ratio arithmetic family in HGR5
is a different regime and must not be substituted into that theorem.

## 1. The Gram estimate and finite resonant budget

Expand the occupation integral of the squared average. The diagonal
terms cost C/J. For each off-diagonal term, its temporal phase has
modulus one. Cauchy--Schwarz in time and RTA's L2-time estimate bound
it by C|k_i-k_j|^(-delta). No derivative of the temporal phase is
needed. A smooth time cutoff pays the buffered strip. With an inserted
nonnegative smooth compact phase-time amplitude the same calculation
uses precisely RTA's permitted amplitude bounds.

The conclusion is unaffected by multiplying the proposed target by
exp(-imV): that factor has unit modulus, even for a growing m. A
vanishing amplitude is an actual exception, since dividing by it
would require relative rather than absolute control.

For disjoint pieces of one resonant mark range, their nonnegative
activity integrals add to at most the full integral c_sigma m^sigma.
Thus a fixed variation budget cannot give a fixed positive normalized
forcing to each of an increasing number of pieces. Both the Gram
calculation and this activity budget are correctly stated.

## 2. Nearby m,m+1 modes: exact stationary beat suppression

For the frozen-x circle diagnostic, applying the generator to exp(ilv)
and integrating stationarity gives HGR2 with the displayed phase factors.
The sum of the two nonnegative profile factors is at most one, so its
normalized nonzero-index row mass is at most q=epsilon/a0<1.

For a probability Fourier sequence, first use |r_j|<=1 to get
|r_l|<=q for every l!=0. At l=1, all four neighboring indices
1+/-m and 1+/-(m+1) are nonzero when m>=3, so the recurrence gains
a second q. The physical mark bands have size O(1/m), and the
small-angle bound gives Q_i(1)<=C m^(sigma-2). This proves the full
nonperturbative bound |r_1|<=C q^2 m^(sigma-2).

At zero receiver phases, the recurrence is positive. With r_0=1,
its map on nonzero indices is an affine sup-norm contraction, so its
bounded solution is unique and obtained by monotone iteration. The
direct transitions from m and m+1 to zero give the claimed positive
resonant biases. Uniform lower constants are obtained by choosing
fixed nonzero profiles with separated scaled supports, as the example
allows. They would not be uniform over profiles whose positive mass
is itself allowed to shrink to zero with m.

Finite-band interlacing gives a Feller process on the compact circle;
time averaging supplies an invariant probability. Uniqueness of the
bounded Fourier recurrence then identifies it. This frozen diagnostic
is not being used as a kinetic invariant measure.

The kinetic beat has velocity frequency one and spatial frequency
k_2-k_1. If that spatial frequency grows, its transport is not a lower
order error at velocity frequency one. RTA applies with the fixed
velocity character and excludes a persistent nonzero high-spatial beat.
The separate high-phase ratios k_i/m_i^sigma do not pay this mixed
frequency. That distinction is essential and correct.

## 3. Reconstruction of the normalized superlacunary equation

Write phi_j=k_j x+m_j v. For the actual negative-cosine shell field,

    L exp(il phi_j)
      =-exp(il phi_j)[a0 c_sigma |l m_j|^sigma
                  -epsilon sum_i Q_i(l m_j)cos(phi_i)],
    Q_i(M)=m_i^sigma Q(M/m_i).

For fixed l!=0, the same-index term is exactly m_j^sigma Q(l).
For i<j, the bounded cosine difference gives Q_i(lm_j)<=C m_i^sigma.
For i>j, the small-angle bound gives
Q_i(lm_j)<=C_l m_j^2 m_i^(sigma-2). Dividing by m_j^sigma leaves
the two error expressions in HGR4, both tending to zero.

Testing the actual kinetic equation with
m_j^(-sigma)F exp(il phi_j), for a fixed smooth compact phase-time
F, costs O_F((1+|k_j|)/m_j^sigma) in time and transport. The factor
v is bounded on the support of F. The velocity product commutator
costs B_sigma(|l|m_j)/m_j^sigma, which tends to zero by HPS3.
These estimates require no global velocity moment.

The coefficient construction is also legitimate. For each finite
shell collection, use a positive additive baseline and finite
nonnegative corrections, with 1-cos in place of TIP's 1+cos for
the negative-cosine convention. The uniform smooth-test generator
tail is bounded by C||D_v^2F|| sum_(i>N)m_i^(sigma-2), independently
of the k_i. Its convergence and continuity of each finite generator
permit the same actual-law limit as in TIP. The superlacunary
hypotheses imply this tail summability; shell disjointness is explicitly
required for the stable interval bounds.

## 4. Uniqueness, existence, and the full L1(rho) weak-star limit

For l!=0 put

    a_l=epsilon Q(l)/(2a0 c_sigma |l|^sigma).

Since Q(l)<=c_sigma|l|^sigma, one has 2a_l<=q. With r_0=1, the map
r_l -> a_l(r_(l-1)+r_(l+1)) is an affine contraction of norm at most
q on bounded sequences indexed by the nonzero integers. It has one
and only one bounded fixed point.

For any nonnegative smooth compact F of positive rho mass, push the
probability F rho/integral F d rho forward by phi_j modulo 2pi.
Compactness of circle probabilities gives a weak subsequence. Every
Fourier coefficient of its limit satisfies the recurrence, because
the normalized equation holds for each fixed integer l along the
whole original sequence. The bounded fixed-point uniqueness identifies
every subsequential limit with the same angle law, independent of F.
It also verifies positive definiteness of the recurrence solution.

Monotone iteration from zero on the nonzero indices gives r_l>=0.
The smooth nonzero nonnegative profile has Q(1)>0, so r_1>=a_1>0.
Linearity extends the limiting integral to signed and complex smooth
compact tests. Smooth compact functions are dense in L1 of the finite
Radon occupation measure. Because the characters and r_l are bounded
by one, this extends the convergence to every fixed L1(rho) test.
Spatial and velocity cutoffs are removed only at this bounded
approximation step. This is a valid weak-star statement on the same
actual law, not a change of the occupation measure.

## 5. The selected-subsequence LLN and vertical null sections

Normalize rho to a probability and put Z_j=exp(i phi_j)-r_1. Given
previously chosen indices, each of their conjugate centered characters
is a fixed L1 test. Weak-star convergence therefore permits choosing
j_n so that every earlier inner product has magnitude at most 2^(-n).
The diagonal terms in the squared norm of the N-term average cost
at most 4/N. The total off-diagonal numerator is bounded by
2 sum_(n>=1)(n-1)2^(-n), independent of N. Thus the average has squared
L2 norm O(1/N).

At N=n^2 these norms are summable, so the averages tend to zero almost
everywhere by Tonelli or Borel--Cantelli. Between consecutive square
indices, boundedness of Z_j gives a deterministic O(1/n) error.
This proves HGR9 for all N along the selected phase subsequence.

For every fixed x, the distinct integer velocity frequencies are
orthogonal on the velocity circle, whatever the unit coefficients
exp(ik_jx). Their uncentered averages have squared Lebesgue L2 norm
2pi/N. The identical square-index argument makes those averages tend
to zero for Lebesgue-almost every v at that fixed x. The set on which
the selected average instead converges to r_1!=0 is Borel and has
null velocity sections for every x. Periodicity extends the nullity
from one velocity circle to the real line. This proves a singular
carrier with null vertical sections, not uniqueness of those sections.

## 6. Additional theorem: every fixed superlacunary block has product law

Under exactly HGR3's hypotheses, fix K>=1 and integer coefficients
(l_1,...,l_K). Let

    j_1(n)<...<j_K(n),       min_a j_a(n)->infinity.

Then, for every fixed F in L1(rho),

    integral F exp(i sum_(a=1)^K l_a phi_(j_a(n)))d rho
       ->(integral F d rho) product_(a=1)^K r_(l_a).   (HGRA1)

Equivalently every such fixed-size block has limiting angle law equal
to the K-fold product of the single-phase law, relative to every fixed
occupation test. The block need not consist of consecutive indices.

Proof is by induction on K. For a fixed nonnegative smooth F, take any
weak subsequential limit of the K-torus angle distributions. Fix the
first K-1 character coefficients, and let l be the last coefficient.
For l!=0 the combined velocity frequency is

    M_n=l m_(j_K)+sum_(a<K)l_a m_(j_a),
    M_n/m_(j_K)->l.

The first HGR4 condition implies m_(j_K-1)/m_(j_K)->0, which pays
every fixed lower coefficient. The combined spatial frequency divided
by m_(j_K)^sigma tends to zero by k_j=o(m_j^sigma). Test the weak
equation with the combined character and normalize by m_(j_K)^sigma.
The fixed-amplitude commutator is still lower order. All shell rows
except j_K vanish by the same two HGR4 estimates, while its own
Q(M_n/m_(j_K)) tends to Q(l). Thus the limiting joint coefficients,
as a bounded sequence in l, satisfy

    R_l=a_l(R_(l-1)+R_(l+1)),       l!=0.

Their boundary value at l=0 is product_(a<K)r_(l_a) by the induction
hypothesis. The contraction argument is linear in that boundary value,
so the unique solution is R_l=r_l product_(a<K)r_(l_a).
Every limiting Fourier coefficient is therefore the product one.
Compactness identifies every subsequence with the product law.
Linearity and bounded L1 approximation extend the result to arbitrary
fixed F, exactly as in Section 4.

An immediate consequence is convergence of the full, unselected
single-phase Cesaro average to r_1 in L2(rho). Indeed HGRA1 with K=2
implies that its centered pair inner products tend uniformly to zero
as the smaller of the two distinct indices tends to infinity; otherwise
a violating pair sequence would contradict HGRA1. Split the Cesaro
square sum into a fixed finite initial block and its complement.
This gives L2 convergence. No almost-everywhere full-sequence LLN is
claimed without a rate; HGR4's selected-subsequence assertion remains
the proved almost-everywhere statement.

HGRA1 fixes both K and the integer character coefficients. It does
not by itself provide a uniform total-variation estimate, an entropy
bound, or relative errors for growing blocks and degrees. Those are
separate quantifiers, particularly relevant to a Bezout decoder.

## 7. Audit of the separate arithmetic Haar constraint HGR5

Here m_j=M^j+1 has a fixed asymptotic ratio, so HGR4 does not hold.
The proof of HGR5 correctly uses RTA instead. For a transcendental
kappa in (M,M^sigma), the exact quotient velocity frequency is
1-M, and for a nonzero fixed integer block vector its spatial
frequency is

    (kappa-M)kappa^j P(kappa)+O(1),
    P(kappa)=sum_r a_r kappa^r!=0.

The floor errors are uniformly bounded for that fixed vector. Thus
the spatial frequency diverges while the velocity frequency of the
whole character remains fixed. Its velocity factor can be included
in any fixed L1(rho) test for RTA. Every nontrivial block character
therefore has weak-star limit zero. Trigonometric approximation gives
the asserted fixed-block product Haar law.

The inequalities m_j<k_j hold eventually; if needed discard finitely
many initial indices. This does not affect any stated asymptotic.
The Haar quotient moment contradicts a hypothetical independent
biased-phase product with r_1 r_M!=0, but the superlacunary product
theorem HGRA1 cannot be imported into this fixed-ratio family.
There is no contradiction between the two valid results. Neither
supplies a unique velocity decoder or a statement about growing-degree
arithmetic information.
