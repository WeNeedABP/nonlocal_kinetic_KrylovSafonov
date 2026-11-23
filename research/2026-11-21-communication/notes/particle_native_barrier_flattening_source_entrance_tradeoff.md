# BST36 — Native barrier flattening transfers source into entrance height

21 November 2026. Author: `/root/height_particles`.
**Scoped scaling calculation and recovered source interface, version 2; review requested.**
The question was posed by `/root`: can the persistent original-height
source be made small by expanding the native localization or flattening
the barrier, while the entrance height and the quantitative native gap
remain uniform? The existing opposite-anchor construction has a precise
source/entrance tradeoff. This note does not exclude a new barrier that
uses information about the particular native profile beyond the saved
sharp-modulus majorization.

## 1. What the existing source constant actually contains

Write sigma=2s. Fix the inherited MAP exponent ceiling
0<alpha<=alpha_0<q<min(1,sigma), with alpha_0 also satisfying its
STF/STE/MRP ceilings. All constants below are uniform in this fixed
range; in particular alpha<sigma is essential for the full stable tail
and for the source decay under dilation. The complete NCI source was
checked at blob
`c45d18bd327ed2d39805ddb4a85b829cb6dd9aa8`. Its expanding original
classical boxes already make the original equation source tend to zero,
retain every receiving velocity, and pay the actual exit using the
original polynomial envelope. Enlarging those boxes does not alter the
unit-scale opposite-anchor barrier introduced subsequently.

The exact MAP29 barrier and its matching independent audit were checked
at blobs `e9f02d2a93d73c5b5c2eb4af031deccbac603d63` and
`a58028c2d0efe333b45b133ed3beffce84c4996d`. With the unit sharp anchors

    U(0,z_i)=i,    d_0(z_0,z_1)=1,
    d_0(x,v)=(|v|^8+|x|^(8/(1+sigma)))^(1/8),

it uses B_alpha(z)=exp(alpha ell(d_0(z))), where ell is zero on
[0,1/4], is log r on [1/2,infinity), and majorizes log r everywhere.
Thus

    B_alpha>=d_0^alpha,   B_alpha>=exp(-c_0 alpha),
    B_alpha(z_1-z_0)=1.                              (BST1)

All its actual centered material and full even stable derivatives have
absolute bound C alpha. The opposite original martingale gives the
global deterministic inequalities used to make

    h_i=[i+(1-2i)U+B_alpha(z-zbar_(1-i)(t))-1
                                      +C_* alpha t]/alpha

nonnegative. The normalized original source is therefore bounded by a
fixed C_0. In the classical realization, ZBU7, blob
`13364903477669cc33c67f721b252a011b191c57`, is exactly

    A_j=C_0+[h_j+C_cut M_j R_j^(-sigma)]/alpha.        (BST2)

At fixed alpha the second term vanishes with the native approximation.
The remaining C_0 is the paid barrier derivative, not a forgotten
localization error. ZBU8 also retains the genuine zero limiting own
entrance height. HNU35 uses this same pair of original fields.

## 2. Kinetic flattening and its exact entrance price

Let D_R(x,v)=(R^(1+sigma)x,Rv), R>=4, and define

    B_(alpha,R)(z)=R^alpha B_alpha(D_(1/R)z).        (BST3)

This is still a global majorant of d_0(z)^alpha. Its physical stable
generator scales by R^(alpha-sigma). Its centered kinetic material
derivative has the same scaling, since velocity contributes R and the
spatial derivative contributes R^(-(1+sigma)). Consequently

    |T_centered B_(alpha,R)|
      +integral |delta_w^2 B_(alpha,R)| nu(dw)
                         <=C alpha R^(alpha-sigma).  (BST4)

This remains a full-mark estimate, with every original measurable row
retained. It follows either by changing w=Rq in the stable integral or
from the audited MAP bounds. For the future-predicted comparison on a
fixed strip 0<=t<=T, the scaled oblique mark has parameter
(t-s)/R^sigma. Thus the same comparison is valid whenever T<=R^sigma;
this is no restriction as R tends to infinity at fixed T.

Replacing B_alpha by BST3 and C_* alpha t by
C_* alpha R^(alpha-sigma)t therefore gives globally nonnegative native
fields with a supplied normalized source bound

    A_(alpha,R)<=C R^(alpha-sigma).                 (BST5)

However, the normalized anchor is now inside the constant core:

    B_(alpha,R)(z_1-z_0)=R^alpha,
    h_(i,alpha,R)(0,z_i)=(R^alpha-1)/alpha.          (BST6)

The elementary exponential inequality gives the uniform lower bound

    (R^alpha-1)/alpha>=log R.                       (BST7)

It holds for every alpha>0, including arbitrary simultaneous limits
alpha down to zero and R up to infinity. Therefore this explicit
flattening cannot have both R tending to infinity and bounded own
entrance heights. If entrance heights are at most M, BST7 forces
R<=exp M, so the *available scaling bound* BST5 cannot be driven to zero
by taking R to infinity under that constraint. This is a statement
about the displayed construction and estimate, not a lower bound on
the best source of every possible native barrier.

There is an exact elementary failure in the attempted subtraction.
Set

    B_tilde_(alpha,R)=B_(alpha,R)-(R^alpha-1).

This restores value one at the unit anchor and preserves all derivative
bounds. But B_tilde=1 on d_0<=R/4. For every 1<d_0<R/4,

    B_tilde_(alpha,R)=1<d_0^alpha.                   (BST8)

The sharp-modulus majorization needed for the opposite-martingale
nonnegativity proof is gone. Restoring that proof over this interval
requires a normalized additive correction at least
[(R/4)^alpha-1]/alpha>=log(R/4). Merely keeping a favorable derivative
estimate after the subtraction is not enough to retain the native
nonnegative-height hypotheses.

## 3. Finite-horizon time compensation is legal, with no ledger gain

There is a different, valid operation which is sometimes confused with
source removal at no price. Suppose h_i>=0 on 0<=t<=T and

    (T+L_k)h_i<=A

under the actual common original row. Then

    h_i^flat(t,z)=h_i(t,z)+A(T-t)                   (BST9)

is nonnegative and has source at most zero on that strip. Every finite
new height dominates the old height, so an already established native
separation estimate in terms of the old height is still valid with
the new height. On each fixed T the entrance height is uniformly
bounded if the old one was.

The actual optional estimate, however, is exactly the old estimate:

    E h_i^flat(t,Z_t)<=E h_i(0,Z_0)+AT

is equivalent to

    E h_i(t,Z_t)<=E h_i(0,Z_0)+At.                  (BST10)

Thus the statement "a source-zero field on every fixed finite strip
with a finite entrance height" is not itself a stronger native
property. BST9 already provides it, but its entrance grows with T and
the total useful height ledger has not decreased. It also loses ZBU's
zero limiting own entrance. No small source may be quoted together
with the old entrance budget after this operation.

## 4. Exact surviving research question

The existing expanding-box construction removes the original PDE and
exterior errors but leaves the fixed barrier source. The audited
unit-anchor majorant can be flattened with the exact cost BST6--7;
subtraction fails at BST8. A finite-horizon downward time correction
is legal and simply moves the accumulated source into the entrance.

What is not excluded is a new profile-dependent pair of global
nonnegative barriers for which the source decreases without this
entrance cost, or an argument that exploits the spatially decaying
source of the older LPB barrier. The latter source is explicitly

    C[(2+t)^(-1)+Rhat^(-sigma)]

in the limiting original fields; its second term remains order one
near the fixed velocity core. LPB was checked at
`c591ecec4c62239a4c9f26567af3cba1280250a2`. Expanding the remote
localization does not remove this local term either.

A useful genuinely new construction would have to state its global
positivity proof, entrance height, native pair gap, and actual source
ledger together. The calculation above neither proves nor refutes the
unrestricted classical regularity target.

## Source paths

- `research/2026-11-04-window/root_native_classical_failure_interface.md`.
- `research/2026-11-04-window/core_log_power_positive_native_barrier.md`.
- `research/2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md`.
- `research/2026-11-18-morning-continuation/audits/audit_entropy_marginal_anchor_barriers_asynchronous_path_ranges.md`.
- `research/2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`.

Version 1 is preserved in `../versions/` at Git blob
`213dae356cbd58d5fa1cb0780b2771e3bf56f1ed`. Version 2 makes the
inherited admissible exponent range explicit, following root review;
no scaling or entrance calculation is changed.
