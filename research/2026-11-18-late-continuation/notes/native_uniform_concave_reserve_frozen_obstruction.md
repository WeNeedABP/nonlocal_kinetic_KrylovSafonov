# Every paid concave height reserve vanishes on a raised SHC birth

Date: 2026-11-18 UTC. Author: `/root/native_current`.
Identifier: **UCC31**, version 1.
Status: proved frozen-source method obstruction; independent audit
requested. It is not an actual-history or target counterexample.

CRV permits its concave potential, including its exponential parameter,
to change along the native diagonal. SHC's fixed-theta calculation
alone does not cover that freedom. A harmless positive constant added
to the SHC fold gives a uniform source bound for EVERY increasing
concave potential, measured relative to its own actual coarse debit.
The proof averages the full jump deficit against the genuine Gaussian
velocity prior; it does not bound its curvature pointwise uniformly.

## 1. Exact calibration and the raised nonnegative fold

Use SHC31 version 1,
`root_periodic_shannon_frozen_selector_obstruction.md`, exact blob
`9d5559e84f37fd9e54437872f622801bd219b6d2`, and CRV31 version 1,
`alternative_concave_native_reservoir_unweighted_entropy.md`, blob
`44ce4acb1f8b4b1e97250d5e389d5e649c4f1526`.
Both complete statements were read. The same field, common selected
row, product prior, full-stable periodic observer and true Shannon
current are kept.

Fix b>0. Add the phase- and time-constant `b alpha` to SHC15's fold:

    F_alpha=H_alpha+b alpha+alpha^2 C_0(H_0-t).          (UCC1)

This changes no physical row: the CPB selector is still constructed
from H_alpha, exactly as in SHC12. It changes neither B F nor any
receiving difference of F. Global nonnegativity is preserved and
the birth expectation is still O(alpha).

On each birth slice x=x_i at t=0, for EVERY velocity and every
velocity receiver,

    A_i(v):=F_alpha(0,x_i,v)/alpha=b+alpha C_i(v),
    b<=A_i(v)<=b+C alpha,                                (UCC2)

where C_i is a fixed bounded smooth periodic nonnegative function.
The constants may depend on the fixed SHC observer, Lambda and M,
but not on alpha or on a potential chosen below. Also

    0<=-B F_alpha(0,x_i,v)<=C alpha^2.                   (UCC3)

This is the strict local birth inequality of SHC16, with no corner
on these slices. It is not asserted throughout a future strip.
The source law is the actual SHC product birth
`mu_i=(1/2)delta_(x_i) rho(v)dv`, with its fixed Gaussian rho.

## 2. A uniform relative-debit bound on all concave potentials

Let psi_alpha be ANY nonnegative increasing concave C2 function on
`[0,infinity)`, with psi_alpha(0)=0 and finite derivative at zero.
It may depend on alpha, and its curvature and initial slope may
diverge with alpha. Boundedness of psi_alpha is not required; only
its finite values on the fixed birth interval are used.

Write simply psi in the formulas. Concavity gives, for every a>=b,

    0<=psi'(a)<=psi(b)/b.

Consequently on the complete birth/receiver range UCC2,

    0<=psi(A_i(v))-psi(b)<=C alpha psi(b)/b.              (UCC4)

In particular the actual unweighted birth mass of this potential is

    M_psi=sum_i integral psi(A_i(v))dmu_i,
    psi(b)<=M_psi<=(1+C alpha/b)psi(b).                  (UCC5)

These inequalities are uniform even for a sharp alpha-dependent
concave transition within the narrow interval. They bound slopes,
not second derivatives. If psi(b)=0, concavity and monotonicity make
psi identically zero, so all subsequent statements remain valid.

## 3. The full jump source is small after the actual source average

Let L_1 be the one-dimensional constant-row symmetric stable
generator with the same full mark measure. The genuine concavity
deficit is

    D_psi(a,a')=psi(a)+psi'(a)(a'-a)-psi(a')>=0.

At a fixed alpha and finite C2 potential, the complete chain identity
and constant-row duality give

    I_i:=integral rho(v) integral D_psi(A_i(v),A_i(v+w))nu(dw)dv
       =integral rho psi'(A_i) L_1 A_i
                            -integral psi(A_i) L_1 rho. (UCC6)

Every mark is retained. The identity first follows on paired finite
annuli. Bounded smooth periodic A_i and the fixed finite potential
justify the small-mark passage; large marks are bounded at this
birth. Alternatively transfer each paired increment to rho before
integrating. The Gaussian satisfies

    ||L_1 rho||_1<infinity,       integral L_1 rho=0.

Indeed use `||delta_w^2 rho||_1<=|w|^2||rho''||_1` below one and
`||delta_w^2 rho||_1<=4||rho||_1` above one. These are integrable
for every sigma in (0,2).

Now `L_1 A_i=alpha L_1 C_i`, with a uniformly bounded L_1 C_i.
In the second term of UCC6 subtract the constant psi(b), whose
pairing with L_1 rho is zero. UCC4 therefore gives the uniform bound

                     0<=I_i<=C alpha psi(b).            (UCC7)

The fixed physical row is at most q_1, and D_psi is nonnegative.
Thus its actual full jump source is bounded by q_1 I_i. This step
does NOT differentiate the physical row and does not assume source-
receiver symmetry for it.

Combining UCC3--4 with CRV's exact chain formula yields, at the
actual birth,

    S_psi:=sum_i integral [-B psi(F_alpha/alpha)]dmu_i
       =sum_i integral [
           -(psi'(A_i)/alpha) B F_alpha
           +integral q_alpha D_psi(A_i,A_i')nu(dw)]dmu_i
       <=C alpha psi(b)<=C alpha M_psi.                 (UCC8)

The source is nonnegative because the local fold drift is favorable
and psi is increasing and concave. There is no hidden negative
component used to obtain the upper bound. No uniform pointwise
bound on psi'' is needed; it is the Gaussian source integration
and exact symmetric reference duality that make UCC8 uniform.

## 4. Arbitrary positive collections with a paid coarse debit

For each alpha one may choose finitely or countably many such
potentials, with nonnegative amplitudes epsilon_j, or a positive
integrable mixture. Let their ACTUAL total birth debit be

                       D_alpha=sum_j epsilon_j M_(psi_j).

Tonelli and UCC8 give

                       sum_j epsilon_j S_(psi_j)
                                      <=C alpha D_alpha. (UCC9)

If the total coarse debit stays bounded, as required by an entropy
augmentation preserving a finite positive coarse gap, this entire
instantaneous reserve tends to zero. The amplitudes and potentials
may both depend on alpha. The result includes the linear NLA
potential and every CRV exponential parameter theta_alpha, even if
theta_alpha tends to infinity. It is stronger than a fixed-theta
calculation.

The full periodic SHC current remains a fixed negative number.
Adding the reserves in UCC9 cannot change that sign for small alpha.
Its common true-logit material test remains zero at the same birth,
since the raw field and decoder were not changed by UCC1.

## 5. Exact limitation

This is a frozen averaged comparison for the SPECIFIED admissible
raised fold and its potentials. It does not rule out a different
native corrector, a signed/nonconcave functional with its own exact
ledger, an unbounded unpaid coarse debit, or an actual-history
estimate using the same reserves. In particular it does not assert
that a proof must choose the added baseline b alpha; it shows that
the proposed universal instantaneous comparison cannot follow only
from the stated concave-reservoir premises.

The SHC field is a transported smooth calibration, not an asserted
solution of the original kinetic equation. The exact common row and
local source conditions are real at birth, but no macroscopic native
small-work continuation is supplied by this lemma. The target and
the PES/NLA/CRV integrated history gates remain open.
