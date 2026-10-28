# Exact Holder estimate for Lagrangian free-phase projections

Date: 2026-10-28. Author: `/root/l1_countertest`; `/root` independently
derived the same compactification and requested this complete theorem.
Status: complete proper-class candidate; independent audit requested.
The unrestricted authoritative target remains unresolved.

## LPH1. Exact matrix hypothesis and conclusion

Retain the COMPLETE authoritative target in `../../launch_message.txt`,
including all definitions, hypotheses, quantifiers, classical-solution
conventions, exterior values, source, domains and requested conclusion.
Assume in addition that there are real d by d matrices C,D satisfying

    rank [C D]=d,       C D^T=D C^T,                   (LPH1.1)

and a Borel increment kernel kappa such that

    K(t,x,v,v+w)=kappa(t,C(x-t v)+D v,w)               (LPH1.2)

almost everywhere at equation bases and increments. The displayed
kernel is increment-even and has the original stable lower and upper
bounds. There is no additional independent current-velocity argument
outside the displayed d-dimensional projection.

Then the exact target's interior Euclidean Holder estimate holds with
some positive exponent and constant depending only on d,s,lambda,Lambda,
UNIFORMLY over C,D,kappa satisfying (LPH1.1). All d>=1 and all
0<sigma=2s<2 are covered. No numerical exponent is produced.

The algebraic condition says that the row space of [C D] is a
Lagrangian d-plane for the standard symplectic form on the free phase
variables (x-tv,v). This terminology is not an additional assumption;
the explicit two conditions in (LPH1.1) define the class completely.

Examples include C=0,D=I, namely arbitrary k(t,v,w) from XIH; C=I,D=S
for arbitrary symmetric S from SFH; and the partial focal class

    kappa(t,x_E+(S_E-t I)v_E,v_(E-perp),w),

where E is any orthogonal subspace and S_E is symmetric on it. Thus
complementary velocity arguments are allowed precisely when they are
part of the displayed Lagrangian projection.

## LPH2. Normalize the output rows without changing the physical kernel

Full row rank makes G0=CC^T+DD^T positive definite. Multiply the output
by G0^-1/2, replacing C,D by

    Ctilde=G0^-1/2 C,       Dtilde=G0^-1/2 D,

and replacing kappa(t,z,w) by kappa(t,G0^1/2 z,w). This is an invertible
change only of the Borel BASE argument, not of physical velocities or
increments. It leaves the stable bounds and evenness unchanged.
The new pair satisfies

    CC^T+DD^T=I,       CD^T=DC^T.                      (LPH2.1)

Every original kernel therefore has such a normalized representation.
The set of normalized pairs is closed and bounded in a finite-dimensional
matrix space, hence compact. Its limits retain full row rank because
the first identity in (LPH2.1) survives.

The class is invariant under the sharp-failure transformations. Under
the kinetic Galilean substitution at (t_*,x_*,v_*), its phase argument
becomes a constant plus

    C_r(x'-t'v')+D_r v',
    C_r=r^(1+sigma) C,
    D_r=r(D-t_* C).                                  (LPH2.2)

Full row rank is preserved, and

    C_r D_r^T-D_r C_r^T
       =r^(2+sigma)(CD^T-DC^T)=0.

One can then normalize the output rows again. Simultaneous physical
orthogonal rotations right-multiply C,D by the same orthogonal matrix
and preserve both conditions. Changing the backward transport convention
to X'=V by velocity reflection changes D to -D in elapsed time and
also preserves them. No bound on the unnormalized matrix sizes is
needed or inserted.

## LPH3. The original marked raw diagonal remains in this class

Use the original-classical sharp-failure construction and the designated
marked residual-law passage exactly as in FPH2/SFH2. Extend and repair
the coefficient only in its allowed variables (t,z,w). At every fixed
time, the map

    (x,v) |-> Cx+(D-tC)v

has rank d: its row span is obtained from [C D] by an invertible shear
in the input variables. Fubini in these linear coordinates therefore
pays stable/evenness representative repairs on the needed image region.
The original equation/source null base sets are paid by finite-stage
phase absolute continuity, without arbitrary x-dependent repairs.

The additive small-increment baseline replacement and subtraction of
the ONE fixed even finite channel J preserve (LPH1.2). Retain that
channel's count through the ROR limit as in XIH4, so the raw residual
laws approximate the designated Q_alpha rather than unrelated weak
solutions. A weak diagonal gives raw finite-interlacing laws Q_n
converging to the SAME final actual conservative law Q with nontrivial
initial tag

    I=chi(t,X_t),                dt times Q almost everywhere.

Normalize each raw pair C_n,D_n by LPH2. Only the raw laws are claimed
to retain this coefficient form and a literal Markov construction.
No Lagrangian or Markov identification of the limiting coefficient
of Q is needed.

## LPH4. A normalized Lagrangian pencil cannot degenerate at every time

After a subsequence let C_n->C_* and D_n->D_* in the compact normalized
class. The identities (LPH2.1) imply, over the complex numbers,

    (D_*-i C_*)(D_*^T+i C_*^T)
       =D_*D_*^T+C_*C_*^T
          +i(D_*C_*^T-C_*D_*^T)=I.                   (LPH4.1)

Thus D_*-i C_* is invertible. The real-coefficient polynomial
p(t)=det(D_*-t C_*) is NOT identically zero. It has only finitely many
real roots. Choose a closed positive-length interval [t0,t1] inside
the positive horizon of Q and disjoint from those roots. On it,

    B_*(t)=D_*-t C_*

is uniformly invertible. Uniform matrix convergence then makes
B_n(t)=D_n-t C_n uniformly invertible on the same interval for all
sufficiently large n, with convergent inverses.

Put

    H_n=B_n(t0)^(-1) C_n,
    A_n(t)=B_n(t0)^(-1)B_n(t)
          =I-(t-t0)H_n.                              (LPH4.2)

The Lagrangian identity gives
B_n(t0) C_n^T=C_n B_n(t0)^T, hence H_n=H_n^T. The A_n are symmetric,
start at I, and stay invertible throughout the connected safe interval;
therefore they are positive definite there. Uniform convergence and
invertibility give common bounds

    a_- I<=A_n(t)<=a_+ I,
    sup_n ||H_n||<infinity,                            (LPH4.3)

with 0<a_-<=a_+<infinity. In particular M_n=A_n^-2 has uniformly
bounded norm and derivative, and uniformly positive smallest singular
value, as required by LTF. The limits A_*,H_* satisfy the same
properties. These constants may depend on the selected subsequence
and safe interval but are uniform along it, which is sufficient for
the structural-failure contradiction.

The order of the matrices in (LPH4.2) is important: B_n(t0)^-1 is on
the LEFT. C_n and D_n themselves need not commute. Only H_n and
A_n=I-(t-t0)H_n are used as commuting matrices below.

## LPH5. Exact projective transport and transformed Markov velocity

Define for each raw law

    W_n=A_n(t)V_n+H_n X_n,
    Y_n=A_n(t)^(-1)X_n.

Because A_n'=-H_n and X_n'=V_n,

    dW_n=A_n(t)dV_n,
    Y_n'=A_n(t)^(-2)W_n.                              (LPH5.1)

Commutation of A_n,H_n justifies the second identity. The original
coefficient projection is exactly

    C_n X_n+(D_n-t C_n)V_n=B_n(t0)W_n.                (LPH5.2)

Let kappa_n include the small-increment replacement but not the
fixed-channel subtraction. In physical time the transformed residual
velocity density is

    |det A_n(t)|^-1
       [kappa_n(t,B_n(t0)W,A_n(t)^-1 z)
                            -J(A_n(t)^-1 z)].        (LPH5.3)

It depends only on time, W, and its increment z. Bounds (LPH4.3)
give uniform stable comparison constants by the determinant and
inverse-norm calculation in SFH4.4. Linear increment maps preserve
evenness, and centered truncation corrections integrate odd functions
over symmetric annular regions. Together with the cancellation in
(LPH5.1), this leaves zero symmetric drift and no continuous velocity
martingale part.

As in FPH4/SFH5, use the specific raw finite-interlacing construction.
Its additive small-jump driver transforms by the deterministic matrix
A_n(t), giving a deterministic time-dependent additive driver and an
ellipsoidal cutoff. The transformed proposal driver is finite for each
n on this interval, and (LPH5.2) makes every acceptance a Borel function
of (t,W,z) alone. Thus W_n is a common consistent strong Markov velocity
family independent of Y_n, common to all starting states and tags.
This is a literal construction, not an unproved uniqueness inference
from the formal generator.

## LPH6. Fourier passage and the exact spatial-label contradiction

LTF applied to (LPH5.1) gives a common high-frequency bound

    |E_Qn[1_(I=i) exp(i xi dot Y_n(t))]|
       <=C exp[-c(t-t0)|xi|^(sigma/(1+sigma))]

for either tag, at every t>t0 in the safe interval. Initial states
are arbitrary because the velocity estimate is uniform in the starting
velocity and initial positions contribute only unit phases. Lower
frequencies are bounded by one. Thus the majorant is integrable
against every polynomial at each positive elapsed time.

Tagged positions converge at every deterministic time since X is
continuous, and A_n^-1(t)->A_*^-1(t). Hence the bound passes to the
law of A_*^-1(t)X_t under the SAME exact-label Q. Fourier inversion
and invertible linear change of coordinates give smooth tagged spatial
densities for X_t itself. No Markov property of Q is asserted.

At almost every such time the exact LSP classifier makes the two tagged
laws mutually singular. TFS applied under their positive initial tags
gives full spatial support. Their continuous densities cannot be
segregated: an open ball where one is positive has positive mass for
the other, and continuity produces an open overlap. This contradiction
excludes the alleged failure sequence.

Every normalized Lagrangian sequence has the compact limit and safe
interval in LPH4. Thus the contradiction is uniform over the original
unnormalized C,D and kappa. The audited sharp-failure/temporal bridge
returns LPH1's exact structural Holder estimate.

## LPH7. Dependencies and the unreached general class

The original-classical, marked-channel and exact-label sources are
those recorded in FPH/SFH. The new analytic ingredient is LTF,
`coupling_time_dependent_linear_transport_fourier.md`, source
`967f32cd70df5c97f3097277d9c38ce60f505ead`, with its independent
coupling audit. SFH, source
`dd1475c8dab5d9d17c311369ce1ed1a7b92b405b`, records the identical
projective kernel and final density/label interface for symmetric
focal matrices. Here the normalized compact matrix-pair argument
also permits degenerate C, including pure velocity arguments.

The condition CD^T=DC^T is substantive. For general full-rank phase
projections the pencil D-tC can be singular for EVERY real t. Such
projections can retain both position and velocity from a lower-
dimensional kinetic subsystem; the present safe-interval argument
does not apply. LPH must not be summarized as a theorem for arbitrary
linear projections, nor as a resolution of unrestricted k(t,x,v,w).
