# Uniform Holder regularity when rough radial bands are sufficiently separated

Date: 2026-10-28. Author: `/root/entropy_approximation`, with independent
proof-interface work by `/root` and `/root/entropy_approximation/square_dini_audit`.
Status: new proper-class theorem candidate; full independent audit requested.
It does NOT resolve the unrestricted target. The additional hypothesis is
a sufficiently large uniform logarithmic gap between globally fixed rough
increment bands of bounded logarithmic width.

## SAH1. Precise coefficient class and conclusion

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, and W>0. For L>W, let C_L be
the following subclass of the exact classical target. For each kernel there
are ONE constant a0 in [lambda,Lambda] and a set A of real numbers with

    |ell-ell'|>=L whenever ell,ell' in A and ell!=ell',

so that, at every admissible base z=(t,x,v),

    K(z,v+w)=k(z,w)|w|^(-d-sigma),
    k(z,w)=a0 for almost every w outside S_A,
    S_A=union_(ell in A){exp(ell)<=|w|<=exp(ell+W)}.       (SAH1.1)

The multiplier on S_A is otherwise arbitrary measurable in all its
variables, subject only to the ORIGINAL increment evenness and bounds
lambda<=k<=Lambda. The countable band set A is fixed across all base
variables. The baseline a0 may vary between kernels, but is constant for
each kernel. There may be infinitely many bands accumulating at zero or
escaping to infinity. Their number and absolute radial locations are
unrestricted. Boundary spheres have zero increment measure.

There exist L_*>W, an exponent gamma_*>0, and a finite constant C_*,
depending only on d,sigma,lambda,Lambda,W, such that every bounded classical
solution in the EXACT target domain, with a kernel in C_(L_*), satisfies

    ||f||_(C^(gamma_*)((1/2,1) times B_(1/2) times B_(1/2)))
       <=C_*[||f||_(L_infinity(D))+||h||_(L_infinity(Q))]. (SAH1.2)

Here D,Q, the full receiving-velocity strip, the Euclidean Holder norm,
the essential source convention, and the local C1_(t,x)/C2_v classical
convention are exactly those in the repository's authoritative target.
Equivalently sigma=2s. No continuity or modulus of k at the base is added.
The constants do not depend on the number of active bands, their positions,
or the coefficient oscillation inside each band.

The proof is qualitative: it proves existence of a finite sufficient gap
L_* and uniform constants, not an explicit numerical value of that gap.
The cases lambda=Lambda or A empty reduce to the constant stable equation.

## SAH2. Inputs and the finite-band reference theorem

The proof uses the already established EDH theorem
`entropy_approximation_square_dini_holder.md` and its independent audit.
For a kernel differing from a constant a0 only on ONE band
S={r<=|w|<=exp(W)r}, write k=a0+b, with b supported on S. Its uniform
critical square remainder budget is at most

    sup_z int |b(z,w)|^2 min(1,|w|^sigma)|w|^(-d-sigma)dw
       <=(Lambda-lambda)^2 |S^(d-1)| W.                  (SAH2.1)

Indeed min(1,|w|^sigma)<=|w|^sigma, and the remaining radial integral
is exactly the logarithmic width W. The constant scalar baseline is a
one-dimensional Hilbert factor with product a0<=Lambda. Thus EDH gives
one Euclidean exponent gamma>0 and one constant C, uniformly for EVERY
r>0, every a0 in [lambda,Lambda], and every Borel admissible multiplier
on that band. The empty-band class is included.

The new approximation interface is proved separately in
`sparse_annulus_restricted_tva.md` (SBA): a bounded continuous viscosity
sandwich for the fixed ONE-band restricted extremals can be approximated
on compact cylinders by classical kernels still equal to a0 outside that
band, with the exact source bound and controlled whole-velocity norm.
SBA uses the saved TVA/JSR proofs with the explicit constrained selectors;
it does NOT invoke unrestricted Pucci realization and then assume support
was preserved. SAH6 below spells out the resulting Liouville consequence.

The sharp compactness input is read in full in
`same_time_sharp_failure_profiles_20261027a.md` (STF), frozen
`13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`. Its weighted blowup, same-time
normalization, whole-velocity tails, and essential-source interface are
retained. SAH3--SAH5 provide the additional geometry and restricted-operator
passage required here. No MRP or LSP law realization is needed for this
fixed-exponent proof.

## SAH3. Local limits of the rescaled band sets

Suppose L_n->infinity, A_n is L_n-separated, and c_n is any real shift.
The shifted sets A_n-c_n retain the same separation. After a subsequence,
the indicators of

    S_n=union_(ell in A_n-c_n){exp(ell)<=|w|<=exp(ell+W)}

converge almost everywhere on R^d minus {0} either to zero or to the
indicator of ONE band S={r<=|w|<=exp(W)r}, with 0<r<infinity.
They also converge in L1 on each compact increment annulus.

To prove this, pass to logarithmic radius. If the distance of the union
of intervals [ell,ell+W] from zero tends to infinity, the union eventually
avoids every fixed compact log interval. Otherwise choose one interval
meeting a fixed compact log interval along a subsequence. Its left endpoint
is bounded and has a convergent subsequence, say ell_n->ell. Every other
left endpoint has distance at least L_n from ell_n, and so all other
intervals escape every compact log interval. The chosen interval converges
to [ell,ell+W], except at its two endpoints. Exponentiation gives the
assertion; the boundary spheres have Lebesgue and stable-annulus measure
zero. These two cases exhaust subsequences.

Kinetic dilation by a velocity scale r_n replaces A_n by A_n-log r_n.
Galilean base translations and changing the sign of the solution do not
change the increment bands. Hence the geometry survives ALL normalizations
in STF, regardless of the chosen blowup scale.

## SAH4. The exact failure quantifiers permit one fixed exponent

Fix ONCE

    0<alpha<min(1,sigma,gamma),                          (SAH4.1)

where gamma is the one-band Euclidean exponent from SAH2. Keeping alpha
fixed is essential for the local Arzela compactness below. If some finite
gap L has a uniform weighted same-time alpha estimate on the fixed nested
boxes of STF, then STF2 already gives the required positive Euclidean
Holder estimate. Suppose, for contradiction, that for EVERY finite gap
L>W this particular weighted same-time alpha estimate is unbounded. This
is the precise negation needed below; failure of every positive Holder
estimate would in particular imply it.

For every n choose L_n->infinity and a normalized classical input
with kernel in C_(L_n) for which the weighted same-time alpha seminorm
of STF3 tends to infinity. Such inputs exist by the preceding supposition.
Normalize ||f_n||infinity+||h_n||infinity<=1 and take, for example,
seminorm at least n. Each individual seminorm is finite by the original
classical compact derivative convention.

Apply the SAME fixed-alpha weighted blowup STF3 to this sequence. Let
r_n be its phase-pair scale, b_n its boundary distance, and A_n^osc its
oscillation normalization. The blowup boxes have radius
R_n=c b_n/r_n->infinity. Near-maximization gives the sharp same-time
seminorm in the limit, the rescaled sources tend to zero, and the original
far receiving tail obeys exactly

    C (A_n^osc)^(-1) R_n^(-sigma)
         <=(C/S_n^semi) R_n^(alpha-sigma)->0.             (SAH4.2)

Here S_n^semi denotes the diverging weighted seminorm, not the increment
set. This notation distinguishes the two uses.

All rescaled equations satisfy the unrestricted stable Pucci sandwich,
so STF1--STF4 supply their temporal compactness without any additional
coefficient property. Because alpha is fixed, Arzela--Ascoli gives an
ancient continuous limit u with

    |u(t,x,v)|<=C[|t|^(alpha/sigma)+|v|^alpha
                                      +|x|^(alpha/(1+sigma))],
    |u(t,x,v)-u(t,y,w)|<=rho_0((x,v),(y,w))^alpha,
    u(0,0,0)=0,   u(0,x_*,v_*)=1,
    rho_0((x_*,v_*),(0,0))=1.                            (SAH4.3)

Pass to a subsequence with the constants a0_n->a0 in [lambda,Lambda].
Apply SAH3 to the normalized radial supports. Thus their local increment
limit is empty or one fixed finite annulus.

## SAH5. The restricted viscosity sandwich survives the blowup

For an even fixed increment set S and baseline a0 define

    l_S(w)=lambda on S, a0 off S,
    u_S(w)=Lambda on S, a0 off S,
    M_S^+ g=(1/2)int [u_S(w)(delta_w^2 g)^+
                              -l_S(w)(delta_w^2 g)^-]nu_sigma(dw),
    M_S^- g=(1/2)int [l_S(w)(delta_w^2 g)^+
                              -u_S(w)(delta_w^2 g)^-]nu_sigma(dw).

These are the exact extremals for the class lambda<=k<=Lambda on S and
k=a0 off S. The physical stable normalization is used; any saved
(2-sigma) convention is absorbed once into the physical lambda,Lambda.
Every rescaled classical input satisfies

    M_(S_n)^- u_n-h_n <=T u_n<=M_(S_n)^+ u_n+h_n,

with its corresponding baseline a0_n and |h_n| tending to zero.
The restricted extremals are translation invariant in the base variables,
because the annular set and baseline are global for each kernel.

Here is the full added limit check. At a patched viscosity test contact,
split velocity increments into |w|<epsilon, epsilon<=|w|<=M, and |w|>M.
On the small part, the patched smooth test's second-difference bound gives
C epsilon^(2-sigma), uniformly in all admissible support sets and baselines.
On the compact annulus, local uniform convergence of the receiving values,
a0_n->a0, and SAH3's almost-everywhere indicator convergence give convergence
of both extremal integrals by dominated convergence. On the large part,
STF's uniform intermediate growth and (SAH4.2) give
C M^(alpha-sigma)+o_n(1). The same bounds apply to the limit.
First let n tend to infinity with epsilon,M fixed, then epsilon tend to
zero and M tend to infinity. This is the patched-test stability argument
of STF5 with its radial support retained.

Consequently u satisfies, on all negative times and the whole phase space,

    M_S^- u<=T u<=M_S^+ u,                              (SAH5.1)

where S is the empty set or the ONE band from SAH3. Nothing here selects
an unrestricted realizing kernel. For precision at this FIXED order, pay the essential-source interface
by first truncating the ORIGINAL rescaled extremal at a LARGE receiving
radius M, still inside its classical region for all sufficiently large n.
This truncated operator and T u_n are continuous in the base variables,
so their almost-everywhere inequality extends to every base with the
paid error C M^(alpha-sigma)+o_n(1). Only after this step is the test
patched inside its small touching ball. One does not discard the entire
outside-small-ball tail at fixed sigma, and one never evaluates an
arbitrary source representative at a contact point.

## SAH6. One-band Liouville gives the contradiction

SBA transfers the uniform one-band classical estimate of SAH2 to bounded
continuous viscosity sandwiches with that same band. Its constants are
uniform in the band radius, and a kinetic dilation simply shifts that
radius without changing W or (SAH2.1).

For completeness apply it to the unbounded ancient u by the exact standard
clipping argument. On a radius-R backward kinetic box, clip u outside a
constant value interval of height C R^alpha, chosen to leave u and all
receiving velocities up to a fixed multiple of R unchanged in the
equation neighborhood. The modified tail contributes at most
C R^(alpha-sigma) to either restricted extremal. This uses only the
stable upper bound and alpha<sigma; the band support need not be bounded
uniformly in R. After kinetic dilation by R, the solution norm and scaled
source norm are both O(R^alpha), and the band is S/R, still of width W.
SBA and the one-band EDH estimate therefore apply with constants independent
of R.

Fix any negative physical time t and any two fixed phase points z,z'.
For large R they lie in the inner scaled cylinder at the SAME time. Their
normalized Euclidean separation is at most C_(z,z')/R, since velocity
scales by R and position by R^(1+sigma). Thus

    |u(t,z)-u(t,z')|<=C_(z,z') R^(alpha-gamma)->0.         (SAH6.1)

The approximation error in SBA is sent to zero at each fixed R before
sending R to infinity; its cutoff parameters need not be uniform in R.
Hence u is constant in phase at every t<0. Continuity at the top-time cap
then makes u(0,.) constant as well, contradicting the two values in
(SAH4.3). No spatial-label trace or hypothetical common Markov realization
is used in this argument.

The contradiction proves existence of a finite L_* for which the fixed
same-time alpha estimate is uniform. STF2 then gives a positive Euclidean
Holder exponent, for example its stated alpha/(1+sigma) after reducing
the interior cylinder in the standard nested-box way. This proves the
qualitative conclusion (SAH1.2).

## SAH7. Scope and relation to the saved barriers

This theorem allows infinitely many full-amplitude rough annuli and does
not impose a finite global square-Dini budget. The class is therefore
not being justified by pretending its infinite remainder has finite EDH
norm. EDH is used ONLY on the one-band limit, after the fixed-alpha
compactness argument has reduced the increment geometry.

The class can even lie outside every finite bounded-Hilbert-plus-square-
Dini representation when lambda<Lambda. For example take radii
exp(-jL_*), the midpoint baseline, and choose
0<epsilon<(Lambda-lambda)/2. Put a0+epsilon R_j(z) on band j, where R_j
are independent Rademacher functions of the NON-TIME coordinate x_1
on a phase cube, extended measurably elsewhere and independent of t.
Its constant-baseline square budget is infinite. More generally suppose
k=<b(t,x,v),c(t,w)>+r(t,x,v,w) with bounded Hilbert factors and a
finite uniform critical square budget for r, allowing the full time
dependence of EDH. Fix any time at which the representation and its
bounds hold almost everywhere in phase and increments. Use the diffuse
phase probability mu at this fixed time. Average c(t,.) and r(t,.,.)
over each sufficiently small band in its critical measure |w|^sigma nu(dw), of mass |S^(d-1)|W.
Let c_j be the averaged vector and e_j(z) the averaged residual. Jensen
would give sum_j ||e_j||_(L2(dmu))^2<infinity under the diffuse base
probability mu. But u_j=integral R_j(z)b(z)dmu obeys
sum_j||u_j||^2<=integral||b||^2 dmu by Hilbert-valued Bessel, while

    epsilon=<u_j,c_j>+integral R_j e_j dmu.

The c_j are uniformly bounded and u_j->0, so ||e_j||2>=epsilon/2
for every sufficiently large j, a contradiction. This is the same
mechanism isolated in the saved fixed-prior obstruction EAO, now inside
the asserted sparse-band coefficient class. It is a class-separation
example, not a constructed irregular classical solution.

The fast-cell example FCO remains consistent: a very fine shell can alter
an old rapidly oscillating coefficient at macroscopic order. SAH does not
claim convergence to that old coefficient. Its limit is allowed to retain
ANY admissible coefficient on the surviving band; the one-band estimate
is uniform over all such coefficients.

The proof requires one global radial band pattern and one constant baseline
for each input kernel. It supplies no assertion for base-dependent band
locations, full-amplitude activity on every logarithmic scale, or arbitrary
measurable kernels outside this additional class. The unrestricted target
therefore remains unresolved even if SAH and SBA pass their audits.
