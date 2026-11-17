# Root audit of the direct residual-pressure bound

Date: 2026-11-17 UTC. Auditor: /root.
Verdict: **NO_GAP_FOUND in the scoped estimate and its stated limitation.**
Target: RPT26 v1, `notes/fourier_direct_residual_pressure_bound_from_conditional_spread.md`,
blob `f0bf7d5c6e34716f4fdc7a4cfe15d82ddf1171b9`.

I read the complete candidate and independently reconstructed each
estimate. The complete NVR and NRC sources were reread immediately
before this audit; MAL's same-law proof and its provenance revisions
were already inspected in full. The result uses an actual fixed
p>4 velocity moment, not a formal conditional moment closure.

## Normal equations and current

Let A=V-vbar, Z=Sigma^(-1/2)A, and e=U-u-b dot A.
Differentiate E_y(eA)=0 using the centered Student score s_j.
All mean-derivative terms vanish by E_y e=E_y(eA)=E_y A=0.
The surviving equation is Sigma partial_j b=E_y(eA s_j).
Differentiating E_y e=0 also gives
partial_j u-b dot partial_j vbar=E_y(e s_j).

The random variables 1 and the coordinates of Z are orthonormal
in the current conditional L2 space. Bessel therefore gives the
risk-weighted bound on the score matrix G with no inverse-Gram
loss: ||G||_F^2<=C epsilon^(-2)R_y.

Substitution into the exact third-pressure current gives T=2 int m H:G,
where H_(j,i)=E_y(e A_j Z_i). Cauchy--Schwarz in the finite tensor
Hilbert space yields ||H||_F^2<=R_y E_y(|A|^2|Z|^2).
Since |Z|^2<=tr(Sigma^(-1))|A|^2, the displayed fourth-moment
factor is valid. No conditional fourth moment is replaced by a
conditional covariance square. This proves RPT9.

## Actual global moment and exponent

MAL gives D0<=C/Phi_sigma(epsilon) on its actual buffered strip.
For fixed p>4, conditional Jensen and centered-moment control give
M4^(1/2)<=C_p(E_y<V>^p)^(2/p).
Apply Holder with p/2 and p/(p-2). The conditional risk satisfies
0<=R_y<=1/4, so its conjugate power integral is bounded by a
constant times R. The other factor integrates exactly to the
actual unconditional p-th moment. This proves

    |T|<=C epsilon^(-1)Phi_sigma(epsilon)^(-1/2)
                  R^(1-2/p)(E<V>^p)^(2/p).

Both exponents and all three explicit epsilon factors in Section 4
are correct. Homogeneity for an unnormalized finite population
follows because the risk and moment exponents add to one.

The fixed-noise third-moment ledger remains legitimate separately;
the fourth moment is needed for this particular absolute bound.
A fixed higher-dimensional rebuild can supply a fixed larger p,
but p remains finite along the subsequent small-defect limit.

## Complete ledger and limitation

Adding NRC's full collision gives the stated reverse inequality.
The true reset is already included once. If a separate renewal
source is present, its original-parent term must still be added;
RPT does not bound it.

For finite p>4 the exponent 1-2/p is below one, and its reciprocal
is integrable at zero. Thus the resulting upper bound alone has no
Osgood uniqueness/propagation conclusion from a vanishing risk face.
Its observation-width factor also diverges. These are limitations
of this exact estimate, not a proof that every sharper signed
estimate fails.

The shared optimizer-score calculation with ARS is disclosed.
This internal audit is not formal verification and establishes no
unrestricted Holder theorem, source sign, exact-X fiber spread,
or native communication result.
