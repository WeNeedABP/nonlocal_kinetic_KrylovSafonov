# Exact Holder estimate for symmetric matrix focal coordinates

Date: 2026-10-28. Author: `/root/l1_countertest`; `/root` independently
identified the same projective extension before this source was written.
Status: complete proper-class candidate; independent audit requested.
The unrestricted authoritative target remains unresolved.

## SFH1. Exact coefficient class and conclusion

Retain the COMPLETE problem in `../../launch_message.txt`, including
its definitions, classical-solution convention, source and exterior
data, domains, quantifiers, and Euclidean Holder conclusion. Add only
the following hypothesis: for a fixed real SYMMETRIC matrix S of size
d by d and a Borel increment kernel kappa,

    K(t,x,v,v+w)=kappa(t,x+(S-t I_d)v,w)                (SFH1.1)

almost everywhere at equation bases and increments. The original
stable bounds and increment evenness remain in force. There is no
separate current-velocity argument outside the focal coordinate.

Then the exact target estimate holds with some positive exponent and
constant depending only on d,s,lambda,Lambda, UNIFORMLY in S and kappa.
All d>=1 and 0<sigma=2s<2 are covered. This is a qualitative compactness
conclusion and gives no numerical exponent.

In an orthonormal eigenbasis the focal coordinate has components
x_j+(tau_j-t)v_j, with different real focal times tau_j permitted.
The scalar FPH theorem is the special case S=tau I_d. Arbitrary
measurable dependence on time and on the full d-dimensional focal
coordinate is allowed. No uniform assertion for nonsymmetric matrices
is made here.

## SFH2. Invariance and the designated raw-law diagonal

The kinetic Galilean substitution used in FPH gives exactly

    x+(S-t I)v
       =x0+(S-t0 I)v0
          +r^(1+sigma)[x'+((S-t0 I)/r^sigma-t' I)v'].

Thus the new matrix is S'=(S-t0 I)/r^sigma, still symmetric. Simultaneous
orthogonal rotations preserve symmetry, the stable comparison, and
the target's geometry. Under the elapsed-time/velocity-reflection
convention changing X'=-V to X'=V, the matrix changes to -S and remains
symmetric. The class is therefore invariant under the full original
sharp-failure procedure.

Apply exactly the original-classical and marked residual construction
spelled out in FPH2 and XIH3--4. Coefficient extensions and stable/even
repairs are made only in (t,z,w), z=x+(S-t I)v. The linear map from
(x,v) to z has rank d at every time, so Fubini in these coordinates
pays the representative issue, even when S-t I is singular. Joint
equation/source null sets are paid by the finite-interlacing phase
density, not repaired by arbitrary x-dependent changes. Small-increment
baseline replacement and subtraction of the one fixed even finite
channel J preserve (SFH1.1).

For each sharpness parameter the actual designated Q_alpha is the
marked limit of these raw residual laws. Diagonalize their approximation
as in FPH2/ASC2 to obtain raw finite-interlacing laws Q_n converging to
the SAME final conservative actual law Q, with nontrivial initial tag

    I=chi(t,X_t),                dt times Q almost everywhere.

Only Q_n is asserted to retain a literal Markov construction and the
symmetric focal coefficient, with matrix S_n. The limit Q retains its
actual stable characteristics from the audited original reduction;
no focal or Markov identification of its coefficient is required.

## SFH3. Compactify the eigenvalues and choose one safe interval

Choose orthogonal O_n with

    S_n=O_n diag(tau_(1,n),...,tau_(d,n)) O_n^T.

After subsequences, O_n converges in the compact orthogonal group,
and each eigenvalue converges in the extended real line. There are
at most d finite limiting eigenvalues. Choose a closed interval
[t0,t1] strictly inside the positive horizon of Q and disjoint from
this finite set. It can be chosen with positive length and positive
distance from that set.

For all sufficiently large n, S_n-t0 I is invertible. Put

    C_n=(S_n-t0 I)^(-1),
    A_n(t)=I-(t-t0)C_n=(S_n-t I)(S_n-t0 I)^(-1).

The eigenvalues of C_n converge to 1/(tau_j-t0) for finite tau_j,
and to zero for eigenvalues escaping to either infinity. Hence C_n
converges to a finite symmetric matrix C_*. The eigenvalues of A_n
are

    a_(j,n)(t)=(tau_(j,n)-t)/(tau_(j,n)-t0).

On the chosen interval they are positive and uniformly bounded above
and below. For finite limiting tau_j their limits are the displayed
positive ratio, and for divergent eigenvalues the limit is one.
Consequently A_n, A_n^-1 and all their fixed derivatives converge
uniformly to A_*(t)=I-(t-t0)C_* and its inverse. In particular there
are deterministic 0<a_-<=a_+<infinity, uniform in n and t, such that

    a_- I <= A_n(t) <= a_+ I.                          (SFH3.1)

The deterministic transport matrices

    M_n(t)=A_n(t)^(-2)

therefore have common bounds on norm, smallest singular value and
first derivative. For instance ||M_n||<=a_-^-2,
|M_n^T e|>=a_+^-2, and
||M_n'||<=2a_-^-3 sup_n||C_n||. These constants may depend on the
chosen limiting eigenvalues and safe interval; they are uniform along
the sequence, which is exactly what the contradiction requires.

Symmetry is used here to obtain this orthogonal, uniformly conditioned
compactification. It is not silently replaced by an assertion that
resolvents of arbitrary nonnormal matrices are uniformly bounded.

## SFH4. Exact matrix straightening and actual transformed kernel

For each raw law on this interval define

    W_n=A_n(t)V_n+C_n X_n,
    Y_n=A_n(t)^(-1)X_n.

Since A_n'=-C_n and X_n'=V_n,

    dW_n=A_n(t)dV_n,
    Y_n'=A_n(t)^(-2) W_n=M_n(t)W_n.                   (SFH4.1)

The second identity uses commutation of A_n and C_n, both functions
of S_n. The original focal coordinate is exactly

    X_n+(S_n-t I)V_n=(S_n-t0 I)W_n.                   (SFH4.2)

Write kappa_n for the original focal increment density after the
small-increment replacement and before subtracting J. With z the
new W increment, the transformed residual density in PHYSICAL time is

    ell_n(t,W,z)=|det A_n(t)|^(-1)
      [kappa_n(t,(S_n-t0 I)W,A_n(t)^(-1)z)
                         -J(A_n(t)^(-1)z)].          (SFH4.3)

There is no time-change factor in this formula. The varying transport
matrix is retained in (SFH4.1) and paid by LTF instead. If the original
residual lower bound is lambda_r=lambda/2, (SFH3.1) gives lower and
upper stable constants

    lambda_r a_-^(d+sigma)/a_+^d,
    Lambda a_+^(d+sigma)/a_-^d,                        (SFH4.4)

uniform in n. The density is even in z. The truncation correction
between centered Euclidean and linearly transformed truncations is
an odd integral over a bounded symmetric annular region, so it is
zero. Equation (SFH4.1) already cancels the continuous finite-variation
terms. No new drift or continuous velocity martingale is created.

## SFH5. Literal transformed Markov family and Fourier smoothing

Use the specified raw finite-interlacing realization, not an arbitrary
weak realization with the same formal generator. Its additive
small-jump residual driver, multiplied by the deterministic matrix
A_n(t), becomes a deterministic time-dependent additive driver; its
cutoff region is the ellipsoid A_n(t){|w|<delta_n}. Its finite proposal
driver transforms by the same deterministic mark map and remains
finite for each n on the safe interval. By (SFH4.2), every transformed
acceptance is a Borel function of (t,W,z) only.

Thus W_n is one consistent time-inhomogeneous strong Markov velocity
family independent of Y_n, common to both tags and all starting states,
with precisely (SFH4.3). This statement does not require uniqueness of
a general limiting martingale problem. Conditional on the raw state
and tag at t0, apply LTF to (SFH4.1), using the common constants in
(SFH3.1)--(SFH4.4). Arbitrary initial velocities cause no loss, and
initial positions add only unit phases. For each tag i and |xi|>=xi0,

    |E_Qn[1_(I=i) exp(i xi dot Y_n(t))]|
       <=C exp[-c(t-t0)|xi|^(sigma/(1+sigma))].        (SFH5.1)

The low-frequency bound is one. Constants are uniform in n, so this
majorant is integrable against every polynomial at every fixed t>t0.

## SFH6. Pass to Q and exclude the exact spatial tag

The limiting X has continuous paths, and A_n(t)^(-1) converges to the
invertible A_*(t)^(-1). Thus tagged Y_n(t) converge at every deterministic
t in the safe interval to A_*(t)^(-1)X_t under the SAME exact-label Q.
Passing (SFH5.1) gives smooth tagged densities for this linear image,
and hence for X_t itself. No Markov property of Q is used in this step.

At almost every such time, LSP says the two tagged spatial measures
are mutually singular. Each has positive mass and full spatial support
by TFS, applied to Q under its initial tag. Two continuous nonnegative
densities with those properties cannot be mutually singular: an open
ball where one is positive has positive mass for the other and hence
an open smaller region of simultaneous positivity. This contradiction
excludes the alleged failure family.

Every symmetric matrix sequence admits the eigenvalue compactification
used in SFH3. The contradiction therefore excludes failure uniformly
over S, despite possible divergent eigenvalues in only some directions.
The audited sharp same-time/temporal bridge returns the structural
Holder estimate claimed in SFH1. No regularity is needed at any of the
finitely many limiting focal times themselves.

## SFH7. Dependencies and exact limits of the result

The original reduction and marked-law sources are those listed in
`focal_kernel_exact_holder.md` (FPH), source
`b76783d4bd6fa256cbd3e6757b4735d948f180ff`, whose separate interface
audit is `focal_kernel_holder_countertest_audit.md`, blob
`c60f8090c7f857ce6c72da5cb8ef3a836d1a7c2f`. The new analytic input is
`coupling_time_dependent_linear_transport_fourier.md` (LTF), proved
from the independently audited NDF actual-channel argument.

This theorem allows several different real focal times in orthogonal
velocity directions, arbitrary measurable time and focal-coordinate
dependence, and no separate current-velocity argument. It does not
cover arbitrary nonsymmetric/nonnormal focal matrices, additional
independent v variables, or general k(t,x,v,w). The complete original
problem therefore remains outside this proper-class result.
