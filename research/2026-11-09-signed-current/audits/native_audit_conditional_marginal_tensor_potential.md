# Independent audit of the conditional-marginal tensor potential

Date: 2026-11-09 UTC. Auditor: /root/native_regularization.
Source: `../notes/conditional_marginal_tensor_potential_and_fine_face.md`.
Source Git blob: `7f96b16c3936fb297c9f8263bb946223730e0f36`.
Verdict: **NO_GAP_FOUND in the stated fixed-prior identities and fine-face scope**.

This is an independent reconstruction of CMN2, CMN5--10, and CMN13,
including the comparable-reference scope. I contributed the separate
transport discussion cited in CMN, so this audit is not independent
evidence for that separate transport note. I did not assume a signed
current inequality or a target theorem from any of these calculations.

## Conditional density and coefficient bounds

The fixed Student velocity noise is independent of the source and the
extra correlated Gaussian noise and does not enter observed x.
Conditional on that x, the remaining velocity is therefore a probability
mixture convolved with the same Student density. This proves CMN2 with
exact upper constant `||r_H||_infinity`; no actual source velocity moment
is needed. The marginal is the physical x marginal.

The coefficient bounds in CMN3 are inherited from the exact FST
fixed-radius/fixed-Student statement. Applying an extra positive common
convolution preserves both matrix bounds by conditional averaging. The
Gaussian observation does not change the actual source label inside
the tensor.

## Joint Hessian

For a scalar entry, set `epsilon=p-1`, `w=P^p m^(1-p)`, `A=N/P`.
For a linear increment write `P'/P=a`, `m'/m=b`, and
`N'/P=C+A a`, so the induced first derivative of `A` is C.
Direct second differentiation gives

    F''=w[2C^2+4epsilon A C(a-b)
                         +p epsilon A^2(a-b)^2].

Completing the square gives exactly CMN6, since
`p epsilon-2epsilon^2=epsilon(2-p)>0`. Minimizing the quadratic in
`a-b` instead gives the constant `2(2-p)/p` in CMN7. Summation over
entries and positive covariance directions proves CMN5--7.

The lift of m constant in v solves the same covariance heat equation:
the x block is its actual marginal heat equation, while its mixed and
velocity derivatives vanish. This is why the score is
`grad log(P/m)`. It is not legitimate to replace that score by the full
spatial score of P; the source expressly retains the distinction.

At fixed positive covariance, Gaussian conditional-score moment
bounds and the bounded pre-copy coefficient label give the finite
weighted gradient integrals needed for cutoffs. The factor
`w<=K_H^epsilon P` also controls the marginal-score term after v is
integrated. There is no integration of the infinite constant-in-v
reference measure by itself.

## Positive polarization and fine face

I expanded both sides of CMN9. The identity is exactly the BPF
common-background algebra multiplied by `m^(1-p)`. Each remainder is
nonnegative because the Frobenius bounds use the same `M_*`.
Also `||Delta||_F^2<=4M_*^2`, and
`H_p(u)<=2p u(1-u)` for `1<p<2`; this follows either by the endpoint
linear bound and symmetry, or direct differentiation. Hence the first
term is at most `4M_*^2 wU` and the two remainder terms together are
at most another `4M_*^2 wU`. This proves CMN10 with the stated constant.

Thus an inherited fine-risk estimate gives the same fine estimate for
Q, uniformly in the extra Gaussian age. This removes the specific
density-power inflation of BPF. The source correctly does not infer
joint convexity or a favorable heat derivative of Q from its positivity.

## Scalar alternative potential

I independently derived CMN13 from the one-direction heat equations

    P_t=P'',
    u_t=u''+2s u',
    (A_i)_t=A_i''+2(s+u_i'/u_i)A_i',

where `s=P'/P` in that velocity direction and the common m is constant.
For `F=U(A0^2+A1^2)`, integration by parts yields

    -d_t int wF
      =int w[2U((A0')^2+(A1')^2)
          +4((1-u)A0A0'-uA1A1')u'
          -2(A0^2+A1^2)(u')^2
          +2epsilon(1-2u)(A0^2+A1^2)s u'
          +4epsilon U s(A0A0'+A1A1')
          +p epsilon U(A0^2+A1^2)s^2].

Substituting `B_i=A_i'+epsilon A_i s` reproduces every term in CMN13.
In particular, the displayed extra term
`2epsilon(A1^2-A0^2)s u'` is necessary. The source's adverse
color-gradient debit after Young completion is real and is not
silently absorbed into ellipticity.

## Reference variant and limits

Two fixed same-exponent Student kernels at different finite positive
scales are comparable in both directions. Multiplication by the same
source measure and convolution preserve those comparisons, proving
CMN14. The common-reference Hessian then uses
`grad log(P/P_tilde)`. Its pure-velocity reference score is bounded by
passing that derivative to the independent Student factor; its spatial
score has no such fixed-scale bound.

The source correctly distinguishes this comparable reference from the
fatter-exponent Student that appears in the true transport flux. The
weight issue, polarization derivative, and full mixed transport are
explicit open obligations. No target or spatial Krylov estimate is
established by the audited statements.
