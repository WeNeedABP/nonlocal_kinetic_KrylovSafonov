# Singular phase pencils contain an exact lower-dimensional kinetic problem

Date: 2026-10-28. Author: `/root/lph_audit`.
Status: complete algebraic/classical reduction; independent audit requested.
This identifies a precise obstruction to a general phase-pair extension.
It is not a counterexample to the authoritative Holder estimate.

## PLE1. A full-row-rank pair whose pencil is always singular

Let m>=1, put d=2m, and split physical coordinates into active and
passive m-dimensional parts. Choose d by d matrices

    C = [[I_m,0],[0,0]],       D = [[0,0],[I_m,0]].

Then `[C D]` has row rank d, but

    D-tC = [[-t I_m,0],[I_m,0]]

has rank m for EVERY real or complex t. Its coefficient phase is

    C(x-tv)+Dv = (x_A-t v_A, v_A).                    (PLE1.1)

An arbitrary time-dependent Borel function of (x_A,v_A) is exactly a
Borel function of the displayed phase and time: recover
`x_A=z_1+t z_2`, `v_A=z_2`. Thus the missing safe interval is not
just a defect of a chosen coordinate proof. This phase retains a
complete lower-dimensional kinetic subsystem.

The Lagrangian identity fails: `CD^T-DC^T` has blocks
`[[0,I_m],[-I_m,0]]`. This is consistent with LPH, which excludes
all-times-singular pencils by its exact isotropy identity.

## PLE2. Exact lift of every lower-dimensional classical instance

Take ANY instance of the complete authoritative problem in dimension
m, with exponent sigma=2s and increment kernel k_m(t,x,v,w). Define
its amplitude for w!=0 by

    a_m(t,x,v,w)=k_m(t,x,v,w)|w|^(m+sigma).

This is measurable, even in w, and lies between lambda_m and
Lambda_m. At w=0 choose any value in that interval. Let

    c=integral_(R^m)(1+|z|^2)^(-(2m+sigma)/2) dz.

In dimension d=2m define

    k_d(t,x,v,(u,z))
       =c^(-1) a_m(t,x_A,v_A,u)
                             |(u,z)|^(-2m-sigma),
    f_d(t,x,v)=f_m(t,x_A,v_A),
    h_d(t,x,v)=h_m(t,x_A,v_A).                        (PLE2.1)

The new kernel is increment-even and satisfies the exact d-dimensional
stable bounds with constants lambda_m/c and Lambda_m/c. It has the
phase form (PLE1.1), since its base argument (x_A,v_A) is recovered
from that phase. There is no extra separate velocity argument.

For u!=0,

    integral_(R^m) |(u,z)|^(-2m-sigma) dz
                          =c |u|^(-m-sigma).

Consequently the d-dimensional operator applied to f_d equals the
m-dimensional operator applied to f_m exactly. To justify the PV and
Fubini statements for the original classical convention, use the
even centered second difference. Its absolute integral is bounded
near u=0 by the local C2 velocity bound times |u|^2, and its tail
by the global boundedness of f_m. Integration in z then gives the
usual integrable bound `min(|u|^2,1)|u|^(-m-sigma)` after a local
velocity split. No regularity of exterior values is required.

Also `partial_t f_d+v.grad_x f_d` equals the original active transport.
If x belongs to B_1 in R^(2m), then x_A belongs to B_1 in R^m;
the same implication holds for equation velocities. Hence f_d is a
bounded classical solution on the exact d-dimensional domains, with
the original exterior-data convention and the lifted bounded source.
Its supremum norms agree with the original ones by taking passive
coordinates zero.

Restricting the d-dimensional interior Holder seminorm to passive
coordinates zero gives the m-dimensional seminorm. Therefore a
structural Holder theorem for ALL full-row-rank phase pairs in
dimension 2m would imply the unrestricted exact authoritative theorem
in dimension m, with constants depending only on m,s,lambda_m,Lambda_m.
Conversely, every genuine lower-dimensional failure instance lifts
exactly to this singular-pencil class. No base-Lipschitz approximation,
vanishing error, or limiting NFE encoding is needed for this statement.

## PLE3. What the matrix-pencil classification does and does not give

The standard strict-equivalence decomposition of a square pencil has
regular square blocks and right/left rectangular singular blocks.
Writing a right block as L_e of size e by (e+1), its transpose has
size (e+1) by e. A square singular pencil has equal numbers of right
and left blocks. Full row rank of `[C D]` excludes a left block of
index zero, but permits positive left indices and right index zero.
The pair in PLE1 consists of m left blocks of index one paired with
m right blocks of index zero.

Source checked directly: Iwata--Takamatsu, *On the Kronecker canonical
form of singular mixed matrix pencils*, SIAM J. Control Optim. 55
(2017), Section 2 and Theorem 2.1, pp. 2136--2137:
https://www.opt.mist.i.u-tokyo.ac.jp/~iwata/papers/KCF.pdf .
Only the algebraic classification is imported; all kinetic implications
in PLE1--2 are proved explicitly above.

For a fixed REGULAR pencil, choosing any safe interval and setting
`H=(D-t0 C)^(-1)C`, `A=I-(t-t0)H` still gives
`d(AV+HX)=A dV` and `(A^(-1)X)'=A^(-2)(AV+HX)`.
Symmetry of H is unnecessary for these identities or for LTF: on a
compact safe interval, invertibility supplies the required singular
value bounds. The problem is uniformity along sharp-failure
normalizations whose limiting pencil may be singular at every time.

Strict-equivalence matrices need not have bounded condition numbers
along such a sequence. Moreover the coefficient can depend jointly
and arbitrarily measurably on all block arguments; block diagonalizing
the pencil does not block diagonalize the jump kernel. Therefore the
algebraic decomposition alone does not yield a closed induction on
dimension. The actual passive-coordinate reduction PGT applies only
when the raw coefficient ignores the passive phase completely, a
condition satisfied by PLE1--2 but not by general coupled singular
blocks.

The next missing obligation for a general-pair theorem is substantive:
exclude the lower-dimensional actual spatial-tag obstruction, or
control coupled singular blocks by a new stochastic argument. Treating
the limiting singular pencil as stationary elliptic, or simply freezing
nearby rough phase arguments, would omit that obligation.
