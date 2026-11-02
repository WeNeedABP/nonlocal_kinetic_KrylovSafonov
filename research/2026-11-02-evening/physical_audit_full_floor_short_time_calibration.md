# Independent audit of the full-floor short-time current calibration

Date: 2026-11-02. Auditor: /root/physical_response.
Verdict: NO_GAP_FOUND in its explicit short-horizon auxiliary scope.

Audited covariance_full_floor_short_time_calibration.md (FFC), frozen
Git blob 031aa3c6852da8bcf87ebdf32628998edf10ae25, in full. The signed
current and true continuation definitions were checked against FPR and
OVR from this folder. This is an actual full stable kinetic law with
smooth state-only coefficient; it is not a sharp-profile failure family.

## Reconstruction

The SDE coefficient k(x)^(1/sigma) is globally Lipschitz and bounded
away from zero. The compensated small driving marks have finite second
moment, while the large driving marks form a finite point process.
Picard construction and interlacing therefore give the claimed common
strong Markov law, with generator v partial_x+k(x)L0_v. Symmetry gives
zero truncation drift. Every physical mark remains in the actual row.

At t=0 the two velocity laws are identical. Thus the noisy posterior
b depends only on observed x and every vertical posterior increment
vanishes. Direct differentiation of the two convolved measures gives

 p'_0=-pX' f m+pX a0 L0 f,
 q'_0=-(pX b)' f m+pX b k+ L0 f,
 beta'_0=-b' m+c0 A0.

Both the coefficient covariance c0 and the physical transport term
have the claimed signs. The far stable tail is controlled by the
choice gamma<sigma; the stated near/far split proves A0 in C_b^2.
The stable self-adjointness identity gives

 integral f L0 A0=integral (L0 f)A0=integral f A0^2>0.

The finite annulus can consequently be chosen once, independently of
the terminal time. Uniform small-mark and large-mark bounds for A0
justify convergence of its truncated operator, and finite-annulus
Fubini justifies the self-adjoint transfer used to make this choice.

The integrated current derivative is legitimate globally. Specifically,
(q_t-b p_t)/t converges in L1 by the convolved weak generator and the
first velocity moment, available because sigma>1. This is exactly
p_t(beta_t-b)/t. Student shift moderation on the fixed annulus bounds
the shifted coefficient multipliers. Strong L1 convergence, bounded
multipliers and pointwise convergence then pass the linear current
term. The same uniform integrability multiplied by |beta_t-b| shows
that the quadratic term divided by t vanishes. There is no unproved
uniform relative-density expansion in this argument.

The transport contribution is not deleted pointwise: its integrated
term integral f L_A m vanishes because f is even, m odd, and A is
symmetric. The remaining derivative is

 c_A=2 (integral pX c0^2) (integral f L_A A0)>0.

Hence the signed frozen current integral equals c_A T^2/2+o(T^2).

For the true posterior, sign(X_T) is a legal classifier. An error with
T R*<=a/2 requires a velocity maximum at least a/(2T). The original
stable upper bound, large/small physical jump split and maximal L2
estimate yield probability at most C T^(1+sigma). Thus the actual
information loss L(T) has that bound. Both the reverse posterior
budget and the forward terminal-predictor bracket budget are paid by
this same L(T).

Because B0=I, OVR's rare-error bound for the actual accepted/rejected
terminal response is O(L(T) log(e/L(T))) up to its smaller square-root
bracket term. For 1<sigma<2 this is o(T^2). FPR's exact response-minus-
frozen-readout convention therefore gives a NEGATIVE continuation
remainder -c_A T^2/2+o(T^2), as stated in FFC6.1. The true response and
frozen current have not been silently identified.

## Interpretation and nonconclusions

This defeats any frozen-current estimate C L(T)^theta with a constant
uniform as T decreases and theta>2/(1+sigma), in particular a uniform
linear or linear-logarithmic payment. Unlike the earlier atomic
calibration, it keeps the entire lower stable floor and upper stable
density bound, one common Markov law and a label determined by the
initial phase.

It does not defeat an estimate with a deteriorating duration constant,
a fixed normalized two-anchor theorem, or the original Holder target.
Its two initial positions stay separated while T decreases. Kinetic
rescaling therefore sends their normalized separation to infinity;
the ancient sharp modulus and fixed-duration failure geometry are
absent. The genuine observation/time/transport faces and full residual
remain necessary in any proposed closing identity.
