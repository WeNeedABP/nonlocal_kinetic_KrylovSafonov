# Independent audit of the global Cauchy eigenfunction receiving-energy construction

Date: 2026-11-17 UTC. Reviewer: /root/native_information.
Verdict: **NO_GAP_FOUND** at the exact scope stated below.
This is a written reconstruction, not formal verification or external
expert certification. The reviewer did not develop the LGE construction.

## Frozen target and supporting inputs

Reviewed completely: LGE26 v1,
`../notes/challenge_global_cauchy_eigenfunctions_and_fixed_gap_receiving_energy.md`,
Git blob **8f0e79b4f119ce51ba5e1417e47cfb0fef3a5d2b**.

Also read the supporting LRE26 construction and its root audit:

* LRE26 v1, b236402da3c40756ede72334e86e9a4ebb00fbf1;
* root LRE audit, 01df9704dee97d8ecea2e4b08bfe13b4a780c4b7;
* the already inspected NLA v2 full natural construction,
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, especially NLA3--4.

The reviewer independently reopened the author-uploaded Le--Sun--Tran
v1 primary text, located Lemma 3.1, its constants (23)--(27), and
the local-split proof establishing opposite Hessian signs. The imported
input is only one finite compact smooth template, finite child cubes,
positive volume fraction, and strict indefiniteness. No local PDE
regularity theorem is transferred to the nonlocal generator. The
paper's numerical ellipticity estimate is not needed for this input.

Primary source inspected:
https://www.researchgate.net/publication/412248949_Unbounded_variation_solutions_for_uniformly_elliptic_equations_in_nondivergence_form_in_dimension_three

The main theorem audited here fixes d=3, sigma=1, one original
ellipticity tuple, one natural Student ground and one positive future
gap. It produces an exact GLOBAL natural eigenfunction and a future
VELOCITY reward. It is not a common spatial-reward/two-color example.

## 1. Normalization and the global baseline

The angular integral in three dimensions is 2pi, and the radial
integral of (1-cos(ar))/r^2 on (0,infinity) is pi|a|/2. Thus
pi^(-2)|w|^(-4)dw has characteristic exponent |xi|, exactly as
LGE1 states. A raw target coefficient is q/pi^2; this is a fixed
conversion and does not vary along the construction.

For p_a=a/[pi^2(a^2+|v|^2)^2], the Fourier multiplier identity
L p_a=partial_a p_a gives

    V_g=(z-3)/(z+1),
    L_1^g V_g=-1-4(z-1)/(1+z)^2.

The second formula also follows from
(partial_a^2 p_a)|_(a=1)/p_1 - V_g^2. I reconstructed it
algebraically and checked the rational identity with symbolic
differentiation. The ground's scalar amplitude cancels throughout.

With z_*=-3+2sqrt(3), A=1+sqrt(3), B=3+2sqrt(3), the factorization
(z-z_*)(z+B)=z^2+6z-3 is exact. Therefore the displayed positive
coefficient a(v)=A(1+z)/(z+B) gives L_a^g F_0=-F_0 globally,
including at its zero. The lower bound A/B and upper bound A
are correct. No division by the vanishing F_0 is used.

The effective paired natural Hessian is

    D^2F_0+2sym(D log g tensor DF_0)
      =8[(1+z)I-12v tensor v]/(1+z)^3.

At the selected radial point its longitudinal eigenvalue is
8(1-11z_*)/(1+z_*)^3<0; the two transverse eigenvalues are
8/(1+z_*)^2>0. A fixed positive diagonal T with TMT equal to
this matrix exists as claimed. This checks the natural drift
contribution that would be lost by using the ordinary Hessian.

For each finite v, sufficiently large marks increase both receiving
radii, so the monotone radial F_0 gives a strictly positive paired
increment on a positive-measure set. Thus S_0(v)>0. Its continuity
on compacts follows from paired small-mark domination and the
complete large natural rate. At infinity,
S_0>=2|L_1^gF_0| tends from below to 2. These observations prove
the global positive lower bound, not merely pointwise positivity.

At the nodal point the signed integral is zero and S_0 is positive.
Hence both increment signs have positive mass. Continuity permits
fixed compact mark subsets away from zero with strict opposite
signs. This justifies the coarse sets used after implantation.

## 2. Fixed template, natural Hessian and all scales

All choices c,T,r and the finite child configuration precede N.
With c=2^160, direct rational arithmetic gives exactly

    G=382349674946639167488/59604644775390625>1000.

The amplitude ratio c rho^2=kappa^2<1 and derivative growth
D=c rho>1 have the required opposite directions. Consequently
the profiles stay uniformly bounded while the local first and
third derivative prefix sums have the powers in LGE14.

The last-containing-open-generation rule is sufficient even at
a child boundary and for other branches: all later supports lie
inside their children's fixed collars. They are absent in a ball
of radius eta r r_(k+1). At the final finite generation there is
no later perturbation. Near the outer boundary all perturbations
are separated by the root collar.

The natural Hessian identity in LGE15 is exact up to its displayed
controlled error. In detail, D^2h_N=T(D^2f_N-M)T, so the seed
H_(F_0)(v_*) cancels TMT. The baseline variation costs O(r),
and the added ground-gradient term costs
O(r |s_k|r_k). Both are O(r|s_k|). One fixed small r preserves
the opposite signs of the ONE finite template at every generation.
The paired Taylor remainder is controlled on a fixed multiple
of r r_k smaller than the next collar. Integration against the
normalized sigma=1 measure gives exactly r|s_k|r_k=rD^k.

The far coarse signs survive because their receivers lie outside
the root and their perturbation is only O(r^2), while changing
the sender from v_* costs O(r). Thus they provide a fixed
positive amount even when the fine mass rD^k is small.

For the full upper bound, a prefix perturbation has amplitude
O(r^2|s_j|r_j^2) and Hessian O(|s_j|). The global small/large
increment split costs O(r|s_j|r_j). The exact conjugated formula
also includes the bounded Student potential term. Future terms
use their separated support and the SUM OF AMPLITUDES, giving
LGE18. No future derivative sum is used.

Outside the root, the natural mark rate above eta r is O(1/r)
uniformly in the sender: small shifted ratios are bounded, and
the complete large rate is uniformly finite. Multiplying by
the total perturbation amplitude O(r^2) gives O(r), even for
senders tending to infinity. This proves the stated global
perturbation control.

## 3. Global strict feasibility and a smooth full-tail selector

For the baseline,
A_0+2F_0/a_ref=(1-a(v)/a_ref)A_0. Since a_ref=4 exceeds the
entire range of a, the multiplicative slack is uniform. Inside
the root, F_N=O(r) and the two-sided increment masses have the
fixed lower bound just proved. Outside, the O(r) perturbation
is smaller than the baseline slack times the global lower S_0.
Decreasing the fixed r therefore gives LGE23 uniformly in N,v.

The denominator H_g is a necessary improvement over a bare
|w|^2 denominator on an unbounded sender domain. Near zero it
has the required quadratic size; on large marks it keeps BOTH
Student receiving ratios. Its integral is uniformly bounded by
the same full convolution split used for the natural large rate.

The scalar tanh approximation error is at most CbH_g pointwise.
Its integral is therefore uniformly small in N and v for one
fixed b. Since S_N has a positive global lower bound, the ratio
defining C_N remains strictly inside (-1,1). Substitution gives

    (1/2)int q_N D_(F_N)dnu
       =(a_ref/2)(A_N-C_N B_(N,b))=-F_N,

with ONE positive upper/lower original row tuple. The selector
is even in the ORIGINAL increment, not in the transformed row.

At fixed N, the quotient D/H_g has bounded phase derivatives.
For small marks, paired Taylor expansion gives bounded scaled
mark derivatives; smoothness at w=0 itself is neither needed
nor asserted in the process construction. For large marks the
quotient is a bounded weighted average of first differences,
and bounded logarithmic ground derivatives give the phase
bounds. Differentiated integrands are dominated by a fixed-N
constant times H_g, whose full integral is bounded. This proves
the global smooth denominator and coefficient claims.

NLA4 uses scaled mark regularity only for the small jump inversion;
the complete large kernel needs bounded phase derivatives and a
finite total natural rate. Both are supplied. Hence the actual
conservative law exists at each fixed N by the stated smooth
construction, without a new arbitrary-Borel-row existence claim.

## 4. Receiving energy and the exact future field

On each final active parallelepiped, the dominant Hessian is
s_N B_* and the remainder has a uniform Hessian bound. In the
centered pair integral, the mixed quadratic/affine term is odd
under simultaneous inversion. Thus arbitrary affine terms do
not cancel the positive quadratic fractional energy.

For d=3,sigma=1, the quadratic squared seminorm scales as
s_N^2 ell_N^6. After its affine part is removed, the bounded-Hessian
remainder has seminorm at most C ell_N^3. The seminorm triangle
inequality preserves a fixed fraction for large N. Summing the
active volumes gives exactly r^6 phi^N c^(2N)rho^(3N)=r^6G^N.
All such pairs stay in a fixed compact where gg' is bounded below;
eta Q=q_N gg'/Z then transfers the lower bound to the literal
full receiving energy. Other marks remain nonnegative.

The global eigen-equation makes e^tF_N(V_t) a bounded martingale
on each fixed horizon after the usual localization. Thus the
semigroup identity holds from every initial velocity of the
actual law. The kinetic position is still integrated from V;
its absence from the payoff is a scope restriction, not a path
modification.

The amplitude alpha_N=G^(-N/4) makes the exact reward and U_N
lie in [0,alpha_N]. The fixed-gap receiving energy is at least
c_T alpha_N^2 G^N=c_TG^(N/2), while the ordinary bracket is at
most alpha_N^2. At a genuine marked reset, the count-times-square
product uses the RECEIVING square. Its nonnegative source term
and E C_T=a_*T give the count-weighted bound in LGE31. The
conditional count identity also pays a terminal-count weight.
There is no conditioning of a receiver on future survival.

For the optional time-averaged velocity reward, the displayed
field and positive exponential coefficient are valid on the
PRE-REWARD strip t<T_1. Once reward accumulation begins, the
martingale is the accumulated reward plus its remaining value;
one must not use the pre-reward field alone as a martingale
through T_2. This qualification is compatible with the frozen
note's earlier-source-strip claim and leaves its terminal-time
theorem unchanged.

## 5. Exact accepted conclusion

No gap was found in LGE2--31 at the declared fixed-order,
fixed-contrast terminal velocity-reward scope. The example rules
out a uniform fresh receiving-energy estimate based only on
bounded exact future harmonicity, genuine Student births and
small ordinary/count-weighted one-color fidelity/work.

It does not contain the common future SPATIAL payoff of NLA or
a nondegenerate second color with a positive coarse Brier face.
Neither can be added by relabeling this construction. It also
does not contradict a sufficiently small uniform Holder
exponent. Those missing premises and the unrestricted target
remain open after this audit.
