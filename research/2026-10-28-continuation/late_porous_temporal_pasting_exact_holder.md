# Uniformly porous temporal switching permits infinitely many affine-clock pieces

Date: 2026-10-28. Author: /root/late_target_audit.
Status: complete proper-class candidate; independent audit requested.
This strengthens FTP's finite-cut theorem. The unrestricted target is open.

## PTP1. Exact extra hypothesis and conclusion

Fix the authoritative d,s,lambda,Lambda and a number eta in (0,1).
Assume there is a closed temporal set E subset [0,1] such that every
nonempty open interval I compactly contained in (0,1) contains an open
interval J with

    J subset I\E,       |J|>=eta |I|.                   (PTP1.1)

On each connected component U_j of (0,1)\E assume

    K(t,x,v,v+w)=kappa_j(a_j t+b_j.x,v,w),   t in U_j,  (PTP1.2)

with all the original Borel, increment-even and stable hypotheses.
The pairs a_j,b_j and the kernels kappa_j can differ arbitrarily between
components. No uniform bounds on their magnitudes or the number of
components are imposed. Values at times in E may be arbitrary admissible
rows. The original solution and source retain their COMPLETE classical
and bounded-exterior conventions from the authoritative statement.

Then the exact interior Euclidean Holder estimate holds with alpha,C
depending only on d,s,lambda,Lambda,eta.

The complement of a closed subset of the line has at most countably many
components. Condition (PTP1.1) also implies |E|=0: a positive-measure E
would have a Lebesgue density point, contradicting the uniform missing
fraction eta in every sufficiently small interval around that point.
There is therefore no positive-time-measure exceptional coefficient set
being concealed in this statement.

In d=1 one may take a_j=0,b_j=1 on every component. This gives the exact
estimate for arbitrary x,v,w-dependent autonomous kernels switched at
a uniformly porous closed set of times, including infinitely many
switches accumulating on a Cantor set.

## PTP2. The porosity survives the actual sharp-failure realization

Use the same original-classical sharp-failure, original-row realization,
marked-channel removal and LSP diagonal as ASC and FTP2. Kinetic changes
of variables act affinely on time, so (PTP1.1) is preserved, with the same
eta, on every interval inside the transformed original time domain.
The transformed affine phase has exactly the formula in FTP2. Time
reflection also preserves interval ratios and porosity.

The raw extension can be made separately on each component U_j, extending
kappa_j only in its phase/velocity argument space. Countable piecewise
gluing preserves Borel measurability. On the null set E use an admissible
baseline for the raw construction; its choice has no effect on a dt
martingale identity or on the equation/source almost-everywhere identity.
Original equation/source exceptional phase sets are still paid by TBI/ROR,
not by changing represented rows on arbitrary positive-time base sets.

Beyond the original time interval use the same baseline and include its
two endpoints in the cut set. This preserves a uniform porosity constant,
for example eta/4: split any crossing interval into its at-most-three
portions inside (0,1) or in the two exterior half-lines. The longest has
length at least one third of the original interval. Trim it to a compactly
retained subinterval of at least three quarters of that length; the old
porosity or the exterior baseline then supplies a hole of at least
eta/4 of the original length. This also handles an interval crossing
BOTH endpoints. Alternatively only fixed
normalized interior time buffers are needed in the following argument.

The additive small-increment replacement and the fixed finite even J
subtraction preserve each component's ASC representation. The countably
many deterministic coefficient switches cause no extra drift: the raw
finite-interlacing construction is valid for Borel time dependence,
and the proof later restricts it to one component before using its
Markov clock. Thus all original-classical and designated-law interfaces
remain those of FTP2/ASC, and the same actual LSP limit Q is retained.

## PTP3. One common interval, without convergence of the entire cut sets

Choose one fixed buffered observation interval I within the LSP physical
horizon. For every raw member n, porosity provides a hole

    J_n=(l_n,r_n) subset I\E_n,
    r_n-l_n>=eta_0 |I|,

where eta_0>0 is the preserved porosity constant. Each J_n lies within
one component of the complement, so its coefficient is a SINGLE ASC
kernel there. The component index need not be constant, finite, or have
a meaningful limit; only that component's arbitrary parameters matter.

Pass to a subsequence l_n->l,r_n->r. Then r-l>=eta_0 |I|>0. Choose a
closed interval J strictly inside (l,r), with positive endpoint buffers.
For every large n, J and those buffers lie inside J_n. Consequently
ALL those raw laws have one ASC coefficient class on the same physical
interval J. No Hausdorff convergence or regularity of E_n is assumed.

Restart both tags at an interior deterministic time of J. TFS and a
common phase box with zero boundary mass supply the convergent positive
raw tagged sublaws, exactly as in ASC3. Normalize the per-component
covectors and pass to ASC's bounded or divergent slope alternative.
The entire killed-clock comparison is placed within the physical buffer
J. ASC's uniform Fourier estimate, actual confined-marginal passage,
clock transfer of the spatial tag and common-support contradiction now
apply verbatim. No path used in that comparison crosses a cut.

An alleged failure family of structural estimates with fixed eta would
necessarily have this subsequence. The contradiction returns structural
alpha,C with dependence only on eta in addition to the original target
parameters. This is the same qualitative sharp-failure conclusion as
ASC; no numerical exponent or direct modulus propagation across a cut
is being claimed.

## PTP4. Examples and exact limits

At most N cuts satisfy (PTP1.1) with, for example,
eta=1/[2(N+1)]: one of the at-most-N+1 gaps of I has length at least
|I|/(N+1), and it can be shrunk slightly to an open retained interval.
Thus FTP is a corollary.

The usual middle-third Cantor set satisfies (PTP1.1) for an absolute
eta>0. An elementary verification is to take a triadic grid length
ell with |I|/9<ell<=|I|/3. The interval I contains a whole grid cell of
that length. If that cell was deleted at an earlier Cantor stage it is
already a hole; otherwise its middle third is a hole of length ell/3.
Shrinking inside the cell if needed gives, for example, eta=1/54.
Arbitrary affine-clock kernels may be assigned independently to its
countably many complementary intervals.

More generally, any uniformly porous temporal cut family works. A bare
measure-zero cut set does NOT give a uniform eta, and a sequence of
increasingly dense finite partitions need not retain any common interval.
The proof does not cover arbitrary measurable time dependence or an
unbounded number of cuts without this porosity assumption.

As in FTP5, the same argument is available for a fixed finite menu of
already audited coefficient classes, including QPU, provided each class
has the full class-preserving original raw realization and a buffered
parameter-sequence contradiction. A formal generator closure alone is
not a substitute. The explicit theorem proved above uses ASC only.

Sources inspected in full: authoritative target; LSP; ASC; the new FTP
reduction. Its fragile step is the SAME physical-buffer raw-to-Q limit,
not a claim that the limiting kernel is piecewise Markov or porous.
