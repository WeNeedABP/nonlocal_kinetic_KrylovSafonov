# Independent audit of BRC28: full stable Brier current and rectangle

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Source audited: notes/product_full_stable_brier_covariance_current_and_rectangle.md,
BRC28 v1, blob ea7e5c9007b96aa5216c747a94e20e286222abe1.
Verdict: **NO_GAP_FOUND in the stated original-row current and actual-law
rectangle scope.** The final numerical/native comparison remains open.

## 1. Kernel and actual posterior derivative bounds

SKR28 v2 was independently audited against the exact Hou--Zhang primary
theorem and FRA's fixed second family. Its relative first derivative
and polynomial translation bounds apply to the SAME convolution K_h,
uniformly as b_1 decreases. They also apply to every positive numerator
K_h*(q mu_i), since ell<=q<=Upsilon at the fixed actual mark.

Differentiating normalized posteriors gives exactly

    Du=U D log(P1/P0),
    DA_i=(DN_i)/P_i-A_i D log P_i.

Thus |Du|<=C kappa U and the coefficient derivatives are bounded by
C Upsilon kappa. Since
D log(PU)=D log P+(1-2u)D log(P1/P0),
the factor PU survives both W and DW. Its segment comparison follows
from the same logarithmic derivative bound. No original source density,
receiver refit or finite-factor representation is used.

## 2. Covariance pairing and the full tail

The flux decomposition is N0=A P0-W, N1=A P1+W.
The entropy gradient difference is -r Z_delta. Pairing the symmetric
translation generator therefore gives the sign and factor r/2 in BRC7.

At eta=kappa|w|<=1, the two differences are bounded respectively by
C eta P^delta and C Upsilon eta PU, with comparable along-segment
densities. Their product integrates to C Upsilon eta^2 B_delta.

For large eta, the important proof organization is to write first

    |delta Z_delta|
       <=C log(e+eta)[P(y)^delta+P(y+D0w)^delta].

This follows directly from the scalar power/log inequality and the
two-sided kernel translation ratio. Multiplying by
|W(y)|+|W(y+D0w)| creates two diagonal and two cross terms.
Only the cross terms require a density comparison, costing ONE
factor (1+eta)^(M delta). This reconstructs the exponent in BRC8;
there is no second such factor. At delta=0 the same reasoning is
the direct log-ratio difference bound.

The radial integrals are finite: eta^2 at zero and
eta^(M delta) log(e+eta) at infinity. The declared
M delta<=sigma/2 gives a structural upper bound uniform in delta.
This proves BRC9 on ALL original marks.

## 3. Shared Euler defect

The CSP functional and any fixed linear repair have the same Euler
defect Delta=P^r k_delta(u). The exact bounds
0<=k_delta<=delta log2 and

    |k_delta'(u)| U<=C delta

follow from
|u^delta-(1-u)^delta|<=delta|log(u/(1-u))|
and boundedness of U times that logarithm. This proves BRC11.

The small-mark product of coefficient and defect differences is
C delta Upsilon eta^2 P^r. For large marks, the bounded coefficient
difference and delta(P^r+P'^r) suffice, and translation preserves
its integral. No inverse cutoff factor appears. This proves BRC12.

I also checked the exact common-flux decomposition. With the
supporting-tangent definition of D_H, its symmetric sum is
minus the density increment dotted with the entropy-gradient
increment. The two positive Bregman terms in BRC10 therefore dominate
ell times the constant-row current with the stated normalization.
The remaining radial term has exactly the displayed factor 1/2.
Combining it with the covariance estimate gives BRC13.

## 4. Actual flow and regularization scope

I reread FRA3.1--3.4. The commutator leaves the positive velocity row
q-lambda/2 and adds the two oblique constant rows lambda/4.
Thus BRC14 has the correct signs. The auxiliary equation has
coefficients a1=lambda b1/4 and a2=lambda/4. Nonnegativity of each
constant-row concave-entropy current and b1<1 prove BRC15.

At a fixed positive observation floor, CSP gradients are bounded
on the declared density ceiling, so the usual flowed-law chain rule
is available. For Shannon, the paired currents are still directly
finite: the gradient differences have the logarithmic translation
bound, and numerator increments have the relative small-mark bound.
For the actual time/transport passage, BRC explicitly assumes FRA's
localization and moment hypotheses. Under these, each original color
has positive mass in a compact set at fixed physical strips. The
positive stable kernel then supplies a polynomial output lower bound,
so individual log densities grow at most logarithmically at infinity.
FRA's weighted derivative bounds and true whole-phase cutoffs justify
the corresponding regularized chain rule and limiting passage.
No first velocity moment or source-receiver symmetry is required.

All fixed linear CSP repairs cancel from conservative paired currents
and from differences of physical-time edges. No h-dependent ceiling
is differentiated.

For conditional k-copy laws, every mark and derivative acts in one
block. The relative kernel bounds retain their one-block constants.
Summing gives the stated factor k, not an isotropic kd-dimensional
stable operator or a hidden sublinear copy constant.

## 5. Rectangle orientation and remaining comparison

Integrating E_t>=E_h-loss gives

    int_t(E(t,H)-E(t,h0))
       <=int_h(E(T,h)-E(0,h))+int_t int_h loss.

This is exactly BRC16, with BOTH physical-time edges in the correct
order. In particular the initial edge has a negative sign on the
right. A characteristic computation would use a graph current and
does not inherit an arbitrary rectangle estimate for that graph.

The scalar test E=h^a, 0<a<=C, indeed satisfies
E_t>=E_h-C E/h while having finite logarithmic width and a vanishing
fine face. Thus the note correctly declines to turn a finite Brier
width bound into the required strict coarse-face comparison.
A native quantitative estimate or additional signed cancellation
is still necessary.

Dependencies checked at use points:
SKR28 v2 d6d1362764f835a282ded962c6af64925e17fe31;
CSP28 v2 63c7990674ab58bf8a66cecf64aeb09c3c618a56;
CAC28 v1 9a0eec6bfb74193c7f775e928a6df3f89bf89950;
FRA 2f510031b18ab0f23d485fe1b806a6c45185c454;
KPF28 v1 ce168742b3c4957b4f800b1abd6619c019708412.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
