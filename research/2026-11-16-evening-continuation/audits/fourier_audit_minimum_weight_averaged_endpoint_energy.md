# Audit of minimum-weight energy against averaged kinetic directions

Date: 2026-11-16 UTC. Reviewer: /root/fourier_contrast.

CANDIDATE_VERSION:
research/2026-11-16-evening-continuation/notes/
root_minimum_weight_endpoint_energy_and_averaged_kinetic_directions.md,
MWE version 1, Git blob 271d9e2bb042681c14a3653a41fe9ecb3958551c.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Separate-worker written reconstruction from the frozen candidate,
PEA2--4 and the stated FEP26 obstruction. The reviewer did not author
MWE. The parent requested this audit after writing the note.
This is mathematical review, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked: MWE2 for all d>=1, 0<sigma<2, 1<=p<=3/2, Hilbert-valued
bounded U, measurable rho with rho^p integrable, full stable receiving
tails, and arbitrary zero sets; outgoing-weight corollary MWE9;
the elementary power estimate MWE10 and its limited factorized role.
Not checked or claimed: a physical occupation theorem beyond the
already established factorized class; an estimate of a mark-indexed
diagonal by an independently integrated energy; or any target
Hölder conclusion for arbitrary rows.

VERDICT: NO_GAP_FOUND in the stated auxiliary scope.

ISSUES:
No material gap found. The use of one symbol B for the uniform label
bound and a different symbol B_1 for an intermediate vector is
consistent. The constants in the three-point calculation can be taken
absolute for p in the displayed compact interval; the only
dimension/order constants enter stable geometry and Fourier comparison.

## 1. Three-point inequality, including zero densities

Let m=min(P,R). If Q>=P/2 then

    min(P,Q)>=P/2>=m/2,
    min(Q,R)>=m/2.

The squared Hilbert triangle inequality gives
m^p||C_1-A||^2 at most
2^(p+1) times the sum of the two intermediate minimum-weight energies.
This constant is uniform for p<=3/2.

If Q<P/2 then the left side is at most 4B^2P^p, while

    |P^(p/2)-Q^(p/2)|^2
      >=(1-2^(-p/2))^2P^p
      >=(1-2^(-1/2))^2P^p.

The density error therefore pays the whole left side. If P=0 the
left side is zero, so no division is needed. The same cases cover
Q=0 and R=0. This independently verifies MWE3, with its error
located on the FIRST leg rather than an uncontrolled second leg.

## 2. Exact geometric decomposition and stable changes of variables

For a in [epsilon,2epsilon], c in [1/2,3/4], epsilon<=1/16,
one has a<=1/8 and c-a>=3/8. Therefore

    beta=a/(c-a) is comparable to epsilon,
    A_0=c/(c-a)=1+beta is bounded between 1 and 4/3.

Direct component calculation gives

    -beta(cw,w)+A_0(aw,w)=(0,w).

Set y=z-beta b_c w. The first vector increment is
U(y)-U(z); the second is
U(z+b_0w)-U(y)=U(y+A_0b_aw)-U(y).
Apply the verified three-point inequality with the three density values
rho(z),rho(y),rho(z+b_0w).

For the first energy and density term, change w'=-beta w.
Since nu(dw)=|w|^(-d-sigma)dw,

    nu(dw)=beta^sigma nu(dw').

For the second energy first translate z to y for each fixed w;
this has Jacobian one. Then put w'=A_0w, giving
nu(dw)=A_0^sigma nu(dw').
All three transformed quantities are exactly M_c, H_c or M_a,
with no missing source/receiver weight. This proves MWE5.

Both changes use the COMPLETE homogeneous measure, so they do not
lose a physical tail or create a mark cutoff. Negative signs are
legal because nu is even. No symmetry of an original state-dependent
row is being assumed.

Average c over its length-1/4 interval and a over its length-epsilon
interval. The first M_c term is bounded by C epsilon^sigma M_kin;
the main M_a term by C epsilon^(-1)M_kin; and the density term by
C B^2 epsilon^sigma H_kin. This proves MWE2. Tonelli applies to
the nonnegative integrands, and the result remains true as an
extended inequality when one of the energies is infinite.

## 3. Outgoing weights and the unsmall density contribution

If P<=2R then P^p<=2^p min(P,R)^p. If P>2R then the same
density difference argument as in Section 1 pays
P^p||C_1-A||^2 by C B^2|P^(p/2)-R^(p/2)|^2.
This proves MWE7, including zero-density endpoints.

For F=rho^(p/2) in L2, the full translation energy in direction
b_a has Fourier multiplier 2c_(d,sigma)|eta+a xi|^sigma.
The endpoint and averaged energies have the SAME normalization.
The function

    J(xi,eta)=int_0^1|eta+a xi|^sigma da

is continuous and sigma-homogeneous. It is positive for every
nonzero pair: if J=0 then the affine function eta+a xi vanishes
for almost every a, forcing xi=eta=0. Compactness of the unit
sphere gives J>=c(|xi|+|eta|)^sigma>=c|eta|^sigma.
Plancherel and nonnegative Fourier integration verify MWE8.

Combining the preceding bounds gives the displayed MWE9. Its
H_kin coefficient is indeed of order one after absorbing constants;
epsilon does not make it small. The explicit warning is necessary.
For the rare posterior in FEP26, the uniform label bound is B=1,
and H_kin is not bounded by its vanishing rare-label variance.
There is consequently no contradiction with FEP26.

## 4. Power-entropy term and its legitimate absorption

Orient R>=P>0 and put D=R^(p-1)-P^(p-1)>=0. Then

    D(a'R-aP)=a'(R-P)D+P(a'-a)D.

Young's inequality gives

    >=(ell/2)(R-P)D
          -(1/(2ell))P^2|a'-a|^2 D/(R-P).

For 1<p<=3/2, concavity of x^(p-1) yields
D/(R-P)<=(p-1)P^(p-2). The adverse term is therefore bounded
by C ell^(-1)(p-1)P^p|a'-a|^2, as MWE10 states.
The equal-density and zero-density endpoints follow by continuity;
at p=1 both power differences vanish.

For reference, Cauchy--Schwarz applied to the power integral gives

    (R-P)(R^(p-1)-P^(p-1))
      >=4(p-1)/p^2 |R^(p/2)-P^(p/2)|^2.

Its coefficient is uniformly comparable to p-1 on this interval.
If a_w=<U,c_w> with ||c_w||<=C_0, the coefficient increment is
bounded by C_0||Delta U||. The MWE2 density error in the physical
power bound is then
C ell^(-1)(p-1)C_0^2B^2 epsilon^sigma H_kin.
Choose epsilon using ell,B,C_0,d,sigma before choosing p near one;
the same p-1 factor appears in the favorable density dissipation
and cancels from the absorption criterion. This verifies the stated
power-calculation scope.

The note does not claim that the remaining M_kin term is free.
Its potential, physical-time derivative, initial/final edges, and
native-law identity remain separate obligations. The proof correctly
retains them.

## 5. The diagonal limitation is real and retained

MWE2 is an inequality for ONE function U(z), integrated over all
marks. If the physical coefficient uses a family U_w(z), applying
MWE2 for each fixed label w introduces a second, independent physical
mark variable in those integrals. It does not control
Delta_w U_w on the label/mark diagonal. A bounded scalar
coefficient family is not automatically a bounded Hilbert vector
with uniformly bounded point evaluations. No such replacement
appears in the checked argument.

Thus the lemma is a valid full-tail, minimum-weight geometric
estimate. It improves the available comparison of a single
bounded label against the continuum of kinetic directions; it
does not by itself resolve arbitrary radial/mark dependence.

## Source and hypothesis checks

The reviewer read PEA2--4 at

    research/2026-10-29-window/root_factorized_power_occupation.md,
    blob 6b070a27abe74cc07f319026ce1036ddfd7f0b54,

and identified its recorded review

    research/2026-10-29-window/coupling_audit_factorized_power_occupation.md,
    blob 4008fd383d09be5fe7eb1c1e0b1fe9f29bb7a79f.

The present audit reconstructs all new MWE claims directly rather
than importing the full PEA occupation theorem. FEP26 was inspected
at blob 56770ab6352df8429c2868113c60a2321cec7b04 to check the outgoing
weight, rare-label and physical-tail scope. No external theorem beyond
elementary Hilbert inequalities, Tonelli and the standard Fourier
Dirichlet identity is load-bearing in MWE2.
