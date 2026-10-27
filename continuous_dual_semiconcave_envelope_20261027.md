# A finite semiconcave envelope of the exact continuous annulus dual

Date: 2026-10-27. Proposal and paired-objective refinement: `/root/entropy_flux`.
Reconstruction: `/root/entropy_flux/boundary_injection_audit`, with a direct
supporting check of the null normalization and continuous duality by
`/root/entropy_flux/boundary_injection_audit/exit_timechange_check`.
Status: written auxiliary reduction; no numerical sign or target conclusion.

Inputs inspected: MBT `whole_remainder_mass_box_transport_20261026b.md`
(`db968bc915b12829420176e9067fa6ebafbdd934`), SWT
`signed_whole_remainder_transport_20261026b.md`
(`12584edf673a58de7eb23fa09bb71c76ce86c514`), SCP
`whole_remainder_synchronous_capacity_20261026b.md`
(`1d6775509029f4db65385ca1f67d17a3c0847e97`), and CRT
`mass_box_c_transform_tightening_20261026b.md`
(`b98812c0b069c066071e1fe673edb2a6be6d0134`).

## CDE1. Exact continuous problem and null normalization

Fix `0<epsilon<R`, `0<a<=A`, `nu(dr)=r^(-1-sigma)dr`, and

    E=[epsilon,R],  S=(-E) union {0} union E,  I=[-R,R].

The two actual nonnull marginal measures are even and have densities
`k_j(w)dw=kappa_j(|w|)|w|^(-1-sigma)dw`, `a<=kappa_j<=A`.
Set `H(d)=g(W+d)-g(W)-ell d`, assume `H` is C2 on `[-2R,2R]`, and put

    L=sup |H'|,  H2=max(0,sup H'').

Thus H(0)=0. Choose a single padding mass `M>4 A nu(E)` and give each
marginal its missing mass at 0 to reach total M. Every padded coupling
has null-null mass at least `M-mass(k_0)-mass(k_1)>0`. Restriction away
from (0,0) is precisely the partial-transport problem allowing either
coordinate to be null; conversely every such partial plan can be padded.
Padding only to the larger individual mass is not sufficient.

The minimum actual annulus action is

    V(k_0,k_1)=min_pi integral H(x-y) d pi.

Because both actual signed marginals are even, their first moments vanish.
Consequently `integral ell(x-y)d pi=0`, independently of the joint plan's
symmetry. This is the exact affine-gauge identity for the actual measures,
not an assumption about conditional bin means.

Continuous transport duality here is

    V=max integral phi k_0 + integral psi k_1,
    phi(x)+psi(y)<=H(x-y),  x,y in S,  phi(0)=psi(0)=0.       (CDE1)

A self-contained finite approximation justification is as follows. Push
the padded marginals to finite grids containing 0 with displacement at
most h. Pushing a coupling forward and lifting a grid coupling using
the conditional cell marginals changes cost by at most `2MLh`. Finite
LP duality applies. Positive null-null mass and complementary slackness
give null-potential sum zero, so an opposite gauge shift sets both to
zero. The transforms below extend each finite optimum into a uniformly
bounded, equicontinuous class without changing its grid objective.
Arzela--Ascoli and weak convergence of the marginals then give a feasible
limiting pair attaining the continuous primal minimum. The primal minimum
exists by compactness of couplings on S squared. This proves CDE1 without
requiring a continuous-duality hypothesis beyond these elementary steps.

## CDE2. Simultaneous regular potentials, including the null point

For any feasible null-normalized pair on S, define successively

    phi1(x)=inf_(y in S) [H(x-y)-psi(y)],       x in I,
    psi1(y)=inf_(x in I) [H(x-y)-phi1(x)],      y in I.        (CDE2)

The first potential increases on S. For every original y in S, its
defining inequality holds for every x in I; hence the second potential
also increases on S. The final pair is feasible on all of I squared.
Null-row feasibility gives `psi(y)<=H(-y)`, so every term defining
phi1(0) is nonnegative, while y=0 gives zero. Thus phi1(0)=0.
The null competitor gives phi1(x)<=H(x), proving psi1(0)=0 similarly.

Each infimum is L-Lipschitz. Subtracting `H2 x^2/2`, respectively
`H2 y^2/2`, makes every function under the corresponding infimum concave;
the infimum is concave. Both potentials are therefore H2-semiconcave,
and satisfy simultaneously

    |phi(x)|,|psi(x)|<=L|x|,
    phi(x)<=H(x),   psi(x)<=H(-x).                         (CDE3)

The row potential is still saturated after the column transform:
feasibility gives `phi1<=inf_I(H-psi1)`, while `psi1>=psi` on S gives
the reverse inequality. No unsupported simultaneous fixed-point choice
is being made. Taking the second infimum over I, rather than separately
extending a second transform taken only over S, also preserves feasibility
inside the omitted gap. This distinction matters for pointwise diagonal
constraints on the full interval.

These transformations cannot lower either actual-marginal objective or
its robust support objective. Hence one may restrict CDE1 and its robust
version to the bounded regular class just described.

## CDE3. Exact robust support and paired diagonal identity

Write, for r in E,

    Phi(r)=phi(r)+phi(-r),   Psi(r)=psi(r)+psi(-r),
    F(z)=a z+(A-a)z_+=max(a z,A z).

Taking the supremum over the independent measurable coefficient boxes
and interchanging only two suprema gives the exact value

    U:=sup_(k_0,k_1) V(k_0,k_1)
      =max_regular_feasible integral_E [F(Phi)+F(Psi)] d nu. (CDE4)

The support maximizers choose A where a grouped potential is positive
and a where it is negative. The grouping preserves original evenness;
separately optimizing the two signs would change the permitted marginals.
Compactness of the regular class and uniform continuity of this support
functional also give attainment.

The exact continuous diagonal has cost H(0)=0, so

    S(r):=Phi(r)+Psi(r)<=0.

At most one of Phi,Psi can be positive. Therefore

    F(Phi)+F(Psi)=a S+(A-a) max(Phi,Psi,0).                (CDE5)

The continuous primal already allows exact common diagonal transport;
no finite-capacity penalty is to be added to this ordinary continuous dual.
SCP remains relevant for product-cell models, where that diagonal resource
is otherwise missing.

## CDE4. Finite nodal outer constraints and quadratic supports

Partition E into positive bins B_i and use their REFERENCE means

    mu_i=nu(B_i),  m_i=mu_i^(-1) integral_Bi r d nu.

Introduce nodal values `u_(+i),u_(-i),v_(+i),v_(-i)`, with
`x_(+i)=m_i`, `x_(-i)=-m_i`, and `u_0=v_0=x_0=0`. Impose

    u_alpha+v_beta<=H(x_alpha-x_beta)  for all labels including 0,
    |u_alpha|,|v_alpha|<=L|x_alpha|.                       (CDE6)

One may additionally impose all nodal L-Lipschitz difference inequalities.
These are exact point costs, not rectangle-supremum costs. In particular,
the column null cap is H(-x_beta), not H(x_beta).

Let `Phi_i=u_(+i)+u_(-i)`, `Psi_i=v_(+i)+v_(-i)`. The grouped functions
are 2L-Lipschitz and 2H2-semiconcave. At each interior mean m_i there
are supergradients `p_i,q_i` with absolute values at most 2L and global
quadratic supports

    Phi(r)<=Q_i^0(r):=Phi_i+p_i(r-m_i)+H2(r-m_i)^2,
    Psi(r)<=Q_i^1(r):=Psi_i+q_i(r-m_i)+H2(r-m_i)^2.        (CDE7)

Thus the finite outer set may impose `|p_i|,|q_i|<=2L` and, for all i,j,

    Phi_j<=Phi_i+p_i(m_j-m_i)+H2(m_j-m_i)^2,
    Psi_j<=Psi_i+q_i(m_j-m_i)+H2(m_j-m_i)^2.              (CDE8)

Every regular feasible continuous pair has a feasible image in this
finite set. A feasible nodal point need not have a continuous feasible
extension; the direction is deliberately an OUTER relaxation.

## CDE5. Exact moments and finite integration upper bounds

Subdivide each B_i into integration cells C=[b,c]. Put

    mu_C=integral_C d nu,  M1_C=integral_C r d nu,
    M2_C=integral_C r^2 d nu,
    w_b=(c mu_C-M1_C)/(c-b),  w_c=(M1_C-b mu_C)/(c-b).

The weights are nonnegative and sum to mu_C. Stable moments are exact:
`integral_b^c r^k d nu=(c^(k-sigma)-b^(k-sigma))/(k-sigma)` when
k differs from sigma, and `log(c/b)` otherwise, for k=0,1,2.

The quadratics Q_i^j are convex. Consequently F(Q_i^j) is convex, and
its chord bounds its integral above:

    integral_C F(Phi) d nu
      <= w_b F(Q_i^0(b))+w_c F(Q_i^0(c)),                 (CDE9)

with the analogous Psi bound. This proves the proposed separate-support
finite envelope. It keeps the signed cost; no negative term is discarded.

A stronger coupled bound uses CDE5. Define the AFFINE quantity

    T_C=mu_C(Phi_i+Psi_i)+(p_i+q_i)(M1_C-m_i mu_C)
         +2H2(M2_C-2m_i M1_C+m_i^2 mu_C),

which is exactly `integral_C(Q_i^0+Q_i^1)d nu`. Since S<=0 and
S<=Q_i^0+Q_i^1, its integral is at most min(T_C,0). The function
`max(Q_i^0,Q_i^1,0)` is convex, so another chord bound yields

    integral_C [F(Phi)+F(Psi)] d nu <= D_C,
    D_C:=a min(T_C,0)
       +(A-a)[w_b max(Q_i^0(b),Q_i^1(b),0)
                 +w_c max(Q_i^0(c),Q_i^1(c),0)].         (CDE10)

Using the exact second moment in T_C avoids a needless quadratic chord
error. On a whole reference-mean bin, its first-moment term vanishes
exactly. This does NOT justify dropping linear terms inside F or the
maximum: the robust coefficient selection depends on their signs. In
particular Jensen's inequality would give the wrong direction if one
replaced an integral of F by F of a mean.

There is a safe null-cap supplement. Pointwise,

    Phi(r),Psi(r)<=Delta(r):=H(r)+H(-r).

Together with S<=0 this implies

    F(Phi)+F(Psi)<=G(Delta),
    G(z):=2a min(z,0)+(A-a)max(z,0).                     (CDE11)

For z<0 both potentials are at most z and negative; for z>=0 their
sum is nonpositive and their positive maximum is at most z. These two
cases prove CDE11. G is nondecreasing. For any certified
`M_i>=sup_(r in Bi) Delta(r)`, set `C_i=mu_i G(M_i)`. Then

    integral_Bi [F(Phi)+F(Psi)] d nu
       <= min(sum_(C subset Bi) D_C, C_i).               (CDE12)

The separate-support version can instead cap each population's bin
bound by `mu_i F(M_i)`. No claim that a capped quadratic is convex is
needed: all minima are taken only after two separately valid integral
upper bounds have been obtained.

## CDE6. Outer optimization, exact MILP form, and limitations

Maximize the sum of CDE12 over the bounded nodal/slopes set CDE6--8.
Its value E_outer satisfies

    U <= E_outer.                                        (CDE13)

Indeed every continuous dual pair maps into that set and its true
objective is bounded above by the displayed finite objective. This is
neither a minimax interchange nor an assumption that nodal feasibility
implies continuous feasibility. Coarse bounds may be very large.

All endpoint Q values are affine in the finite variables and bounded
in absolute value by `B=4LR+H2 R^2`. Each `max(Q^0,Q^1,0)` therefore
has an exact finite mixed-integer representation. For example, with
z the maximum and binary b0,b1 with b0+b1<=1, impose

    z>=0, z>=Q^0, z>=Q^1,
    z<=Q^0+2B(1-b0),  z<=Q^1+2B(1-b1),
    z<=B(b0+b1),  z<=B.

If neither branch is selected, z=0; otherwise the selected Q must be
the nonnegative maximum. When B=0 the representation is simply z=0.
The independent-support version uses MBT's exact positive-part encoding.

Introduce `s_C<=T_C`, `s_C<=0` for each negative baseline term, and
`t_i<=sum_C[a s_C+(A-a)(w_b z_b+w_c z_c)]`, `t_i<=C_i`.
Maximizing sum t_i makes this continuous hypograph formulation exactly
equivalent to CDE12; no additional binary is required for either minimum.
Valid finite lower bounds for s_C and t_i follow from the displayed
endpoint box and cell masses. In particular one may use
`s_C>=-2B mu_C`. The positive maxima must be encoded exactly, rather
than by only their lower epigraph inequalities.

A proved GLOBAL upper bound for this maximization gives an annulus
upper certificate. A feasible maximizing incumbent is only a lower
bound on E_outer; it is not a generator upper bound and, because the
nodal set is outer, need not even be a lower bound on U. Floating solver
reports and unenclosed derivative/moment calculations are probes only.

H2 above is an UPPER curvature bound sufficient for semiconcavity.
Separately estimating a maximum M_i by interpolation usually needs a
two-sided absolute second-derivative bound or another certified maximum
argument. Reusing only sup(H'')_+ for that distinct interpolation error
would be unjustified. The same distinction applies to numerical cost
enclosures. Regularity of exact c-transforms does not automatically
hold with these constants for independently rounded cost matrices.

This is a finite-annulus statement. Exterior original channels, original
kernel realizations, measurable selection of optimal controls, a global
profile, and the required generator sign remain separate obligations.
No whole-target theorem follows from this reduction alone.
