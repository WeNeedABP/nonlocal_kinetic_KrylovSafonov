# Root audit of leading affine-regression transport absorption

Date: 2026-11-17 UTC. Reviewer: /root.
Candidate: ../notes/fourier_leading_regression_transport_absorption_and_pressure_gate.md.
Version: LTA26 v1, blob **6d3b154a9955bb0805db8d408979bd02ff92b45e**.
Verdict: **NO_GAP_FOUND at the stated frozen-parameter scope**.

The complete candidate and its full BCV26 v2 input and independent audit
were read. The reviewer reconstructed both score identities, all
constants in the absorption, the full retained dissipation, and the
face/parameter qualifications. The author proposed the combined score
identity; the reviewer requested that it be preserved and checked the
written derivation separately. This is not a proof of the remaining
centered-pressure current.

## 1. Exact prior, field and legal fluxes

The actual law is the same conservative natural law with its original
increment-even row, canonical ground correction and complete tails.
The dimension and order are explicitly d=1 and sigma>1. The established
moment range p<1+2sigma permits a moment strictly above three, which
is the correct condition for the affine predictor's transport fluxes.
Neither a bounded velocity surrogate nor a different source is used.

The field is the same backward harmonic U. The actual affine ridge
optimizer has normal equations E_y e=0 and E_y[e(V-vbar)]=rho b.
BCV's full collision retains the negative coefficient-square term
c_0 E[b(Y)^2<V>^2]. The calculation below spends only half of it.
Ordinary harmonic work appears with its actual native budget.

## 2. The combined leading derivative

For the fixed Student kernel,
partial_y u=E_y[(U-u)ell_y] and
partial_y vbar=E_y[(V-vbar)ell_y].
The same current b therefore gives

    partial_y u-b partial_y vbar=E_y[e ell_y].

This expression is a combination of two already computed moment
derivatives. It is not the derivative of u-b vbar with b held
incorrectly constant elsewhere. Hence there is no missing b_y term.

The pointwise relative kernel score bound is p/epsilon. Conditional
Cauchy--Schwarz gives D^2<=p^2 epsilon^-2 E_y e^2. Young with coefficient
(c_0/2)E_y<V>^2 yields exactly

    2rho|bD| <=(c_0/2)b^2E_y<V>^2
                 +(2p^2/c_0)(rho/epsilon)^2 E_y e^2.

The denominator E_y<V>^2 is at least one, so dropping it only weakens
the bound. Inserting this in the full BCV collision/transport ledger
proves LTA6 with exactly half the original negative coefficient term
left. Since Ee^2<=R_rho, the linear clock is uniform whenever
rho<=L epsilon. Both parameters remain positive and fixed during
that differentiation. There is no extra receiving trace.

## 3. The exact derivative and the unclosed pressure term

Let ell_tilde=ell-E_y ell. Centered differentiation gives

    partial_y c_v=E_y[(U-u)(V-vbar)ell_tilde],
    partial_y s=E_y[(V-vbar)^2 ell_tilde].

Derivatives of the centers disappear because their centered factors
have zero conditional mean. Differentiating b=c_v/(s+rho), with rho
fixed, therefore gives precisely

    (s+rho)b_y=E_y[e(V-vbar)ell_tilde].

The score oscillation is at most 2p/epsilon. Applying Cauchy--Schwarz
to |e| and |V-vbar| after that bound yields LTA9:

    |b_y|^2 <=(4p^2/epsilon^2)
                    s E_y e^2/(s+rho)^2.

This estimate needs only the conditional second moment. It does not
assert an estimate of H=E_y[e(V-vbar)^2] by that same second moment
times sqrt(E_y e^2). Such a further estimate would generally require
additional information, and the candidate does not use it.

Consequently LTA10 is an exact expression for the remaining current,
not a paid error. The actual third moment suffices for integrability
of H b_y at fixed positive parameters, because e has at most affine
velocity growth and the fixed-parameter derivative bound is finite.
It supplies no uniform clock for H b_y as the observation/ridge
scales shrink.

## 4. Faces and moving parameters

At a genuine product birth, the immutable bit and velocity are
independent conditional on the noisy raw-position observation, so its
ridge slope is zero and R_rho(I)=r_X(I). For a fixed base law, the
minimized ridge value is a positive contraction quadratic form in
the target field. The square-root triangle inequality proves LTA11
uniformly in positive rho, even though the affine predictor itself
can be unbounded. The later upper comparison by r_X(U), and the
same-prior risk transfer to I, prove LTA12.

These statements preserve an actually established product-birth
coarse face and the spatial fine-risk budget. They do not establish
the timing or a positive lower face for every shrinking epsilon.
No all-time lower comparison with r_X is being used.

The positive-ridge envelope gives partial_rho R_rho=int m b^2.
For epsilon variation, the complete minimized integrand is the
nonnegative loss plus the nonnegative penalty, and the actual
Student relative scale score is bounded by C/epsilon. The envelope
therefore gives |partial_epsilon R_rho|<=C R_rho/epsilon.
The two additional reverse physical-time terms in LTA13 have the
correct signs. A time-dependent choice satisfying rho(t)<=L epsilon(t)
does not by itself pay those derivatives.

The accepted conclusion is that full collision and the two leading
affine-velocity transport terms have a bounded clock, leaving exactly
the current centered-pressure expression, the native face timing and
any moving-parameter terms. The target remains unresolved.

