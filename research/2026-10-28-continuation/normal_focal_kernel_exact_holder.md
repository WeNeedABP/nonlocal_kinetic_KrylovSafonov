# Exact Holder estimate for normal matrix focal coordinates

Date: 2026-10-28. Author: `/root/l1_countertest`; `/root` independently
identified the same extension of SFH and requested this exact corollary.
Status: complete proper-class candidate; independent audit requested.
The unrestricted authoritative target remains unresolved.

## NFH1. Precise normal-matrix theorem

Retain the COMPLETE authoritative target in `../../launch_message.txt`
and add the coefficient hypothesis

    K(t,x,v,v+w)=kappa(t,x+(S-t I_d)v,w),               (NFH1.1)

where S is any fixed REAL NORMAL matrix, meaning SS^T=S^T S, and
kappa is Borel with the target's increment-even stable bounds. There
is no separate current-velocity argument outside the focal coordinate.
Then the target's interior Euclidean Holder estimate holds with some
positive exponent and constant depending only on d,s,lambda,Lambda,
UNIFORMLY in S and kappa. All dimensions and all 0<sigma=2s<2 are
included; no numerical exponent is produced.

This extends SFH from real symmetric matrices to real normal matrices.
The argument is the same exact projective raw-law construction, with
singular-value bounds replacing positive-definite matrix order. A
separate fixed-condition-number extension is stated precisely in NFH5;
no uniform theorem for arbitrary nonnormal matrices is asserted.

## NFH2. Normal blocks and one common safe interval

A real normal matrix has a real orthogonal block diagonalization whose
blocks are either a real scalar tau or

    [[a,-b],[b,a]],       b>0.

The latter is multiplication by the complex number lambda=a+i b on
the identified real two-plane. For a sequence S_n, first pass to a
subsequence with a fixed pattern of block sizes and choose the
orthogonal block diagonalizers O_n. Compactness gives O_n->O_*. For
each scalar or complex block parameter lambda_(j,n), pass to a further
subsequence on which it converges to a finite real/complex value or
escapes in absolute value. Only finitely many block parameters occur.

Choose a closed positive-time interval [t0,t1] inside the final law's
horizon that avoids EVERY finite REAL limiting block parameter, including
real limits of complex blocks. Finite nonreal limits need not be
excluded: their distance from the real interval is positive. The
chosen interval has positive length and positive distance from all
excluded finite real values.

For all sufficiently large n set

    C_n=(S_n-t0 I)^(-1),
    A_n(t)=I-(t-t0)C_n.

In a scalar block, A_n is the ratio
(lambda_(j,n)-t)/(lambda_(j,n)-t0). In a complex block it is real
multiplication by that same complex ratio; both singular values equal
the ratio's modulus. Finite block limits give a nonzero continuous
ratio on the compact safe interval. Escaping blocks give ratio one
uniformly in t. Consequently there are 0<a_-<=a_+<infinity, uniform
in n and t, with

    sigma_min(A_n(t))>=a_-,
    ||A_n(t)||<=a_+.                                   (NFH2.1)

The C_n converge to a finite real normal C_*, with zero inverse block
on every escaping component. Hence A_n converge smoothly to
A_*(t)=I-(t-t0)C_*, and the latter is invertible throughout the safe
interval. For M_n=A_n^-2, commutation of A_n and C_n gives

    ||M_n||<=a_-^-2,
    sigma_min(M_n)>=a_+^-2,
    ||M_n'||<=2a_-^-3 sup_n||C_n||.                    (NFH2.2)

These are exactly the common deterministic transport bounds required
by LTF. None requires A_n to be symmetric or positive definite.

## NFH3. Class invariance and the same raw projective realization

Normality is preserved by orthogonal conjugation, multiplication by a
real scalar, subtraction of a real scalar multiple of I, and negation.
Thus all the Galilean/dilation/time-convention transformations in SFH2
preserve the present class: S becomes (S-t_* I)/r^sigma or -S.

The original-classical representative repairs, coefficient extensions,
small-increment replacement, marked fixed-channel removal and raw
diagonal are therefore exactly those already specified in FPH2/SFH2.
They produce raw Markov residual laws Q_n converging to the SAME final
conservative actual law Q with nontrivial immutable spatial tag.

Define on the safe interval

    W_n=A_n V_n+C_n X_n,
    Y_n=A_n^-1 X_n.

The matrices commute because A_n=I-(t-t0)C_n. Thus, without any
symmetry assumption,

    dW_n=A_n dV_n,
    Y_n'=A_n^-2 W_n,
    X_n+(S_n-t I)V_n=(S_n-t0 I)W_n.                  (NFH3.1)

The transformed residual density in physical time is precisely

    |det A_n|^-1
      [kappa_n(t,(S_n-t0 I)W,A_n^-1 z)-J(A_n^-1 z)]. (NFH3.2)

Bounds (NFH2.1) give the same uniform stable comparison as SFH4.4,
since |det A_n| lies between a_-^d and a_+^d and the inverse matrix
has the corresponding norm bounds. Evenness is preserved by every
linear increment map. Centered truncation differences are integrals
of odd functions over symmetric annular regions and vanish. The
finite-variation terms have already canceled in (NFH3.1), so no drift
or continuous velocity martingale part is added.

For the specified raw finite-interlacing laws, the deterministic matrix
noise transformation gives a deterministic time-dependent additive
driver and finite proposal driver. Acceptance depends only on t,W,z
by the last identity in (NFH3.1). Therefore W_n is a literal common
strong Markov velocity family independent of Y_n. No Markov claim
about the final Q is inferred from a formal generator identity.

## NFH4. Smoothness and the exact-label contradiction

Apply LTF using (NFH2.2) and the transformed stable bounds. The tagged
Y_n spatial characteristic functions have a common exponentially
decaying high-frequency majorant at every positive elapsed time after
t0. Tagged X_n(t) converge at every deterministic time because the
limiting X is continuous, and A_n^-1(t)->A_*^-1(t). Hence the bound
passes to A_*^-1(t)X_t under the SAME exact-label Q. Fourier inversion
gives smooth densities for both tagged linear images and therefore
for X_t itself.

At a good time in the safe interval, LSP makes these spatial laws
mutually singular. TFS gives full spatial support under either positive
initial tag of Q. The usual continuous-density/open-ball argument
contradicts segregation. Every real normal matrix sequence admits
the block compactification above, so no structural failure sequence
in this class exists. The original sharp-profile bridge yields NFH1,
uniformly in S, with no assertion at any exceptional focal time itself.

## NFH5. A fixed similarity-condition bound is also sufficient

There is a precisely controlled further corollary. Fix L>=1 and assume
S admits a representation

    S=P D P^-1,
    ||P|| ||P^-1||<=L,

where P is real invertible and D is real normal. Then the same exact
target estimate holds for (NFH1.1), with constants allowed to depend
also on L. This is NOT uniform over unbounded similarity condition
numbers.

To verify the compactness step, combine the real orthogonal block
diagonalizer of D with P and multiply P by a harmless scalar so
||P||=1. Then ||P^-1||<=L. This normalized set of matrices is compact
and has no singular limit. Choose a subsequence P_n->P_* with P_*
invertible, and compactify the normal block parameters exactly as in
NFH2. The block ratios A_n^block and their inverses are uniformly
bounded on the same safe interval; after conjugation,

    A_n=P_n A_n^block P_n^-1,
    ||A_n||<=L ||A_n^block||,
    ||A_n^-1||<=L ||(A_n^block)^-1||.

C_n converge as well, and all the bounds needed for M_n=A_n^-2
follow with constants depending on L. Commutation and the exact
projective identities (NFH3.1) hold for every such matrix. The kernel
and Markov arguments require only these uniform norm/inverse bounds,
not normality of the conjugated matrix. Thus LTF and the same final
contradiction apply.

The similarity class with fixed L is invariant under scalar shifts,
dilations and orthogonal conjugation, because the same P can be used
and the normal block matrix remains normal. It is therefore a valid
fixed-parameter sharp-failure class. Defective matrices and classes
with unbounded similarity condition numbers are not covered by this
corollary.

## NFH6. Sources and remaining scope

The full original-classical and exact-label dependencies are those
listed in FPH and SFH. The directly used new sources are

- `coupling_time_dependent_linear_transport_fourier.md`, LTF source
  `967f32cd70df5c97f3097277d9c38ce60f505ead`;
- `symmetric_focal_kernel_exact_holder.md`, SFH source
  `dd1475c8dab5d9d17c311369ce1ed1a7b92b405b`.

Their separate coupling audits reconstruct the common Fourier phase,
spectral safe interval, literal raw Markov realization and exact-label
limit. The present note changes only the spectral compactification,
replacing real eigenvalue ratios by real normal block ratios and,
in NFH5, a fixed bounded similarity transform.

General dependence separately on t,x,v remains outside these theorems.
The uniform normal-matrix conclusion must not be summarized as a
uniform conclusion for arbitrary real focal matrices. The original
unrestricted problem remains unresolved.
