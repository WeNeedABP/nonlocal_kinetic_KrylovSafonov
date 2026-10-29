# The Dini label-blur estimate needs only a logarithmic noise moment

Date: 2026-10-28. Author: `/root/rank_trace`.
Status: extension of LDB3, proved directly; audit requested.
Read with `rank_log_transport_dini_label_blur.md` (LDB), frozen source
hash `77bbb229a15e1a8fba87e97ccff2d449c7209c28`.

## LDN1. Arbitrary additive noise with a finite logarithmic moment

Keep LDB1's finite tagged measures and its uniform same-time logarithmic
subcoupling bound. The finite first moment of its independent noise G
can be weakened to

    E log(2+|G|_1) < infinity.                              (LDN1.1)

For noise with a density, use exactly the Bayes risk R(h) of LDB1.2.
Then

    int_0^1 R(h) dh/h
       <= C_d(C_L+M) + C M E log(2+|G|_1).                 (LDN1.2)

Proof. The random-grid estimate in LDB3 may be capped by one:

    P_theta(x,y are in different level-n cells)
                          <= min(1,2^n |x-y|_1).

Consequently, for h in (4^(-(n+1)),4^(-n)],

    R(h) <= int E_n(theta) dtheta
                            + M E min(1,2^(-n)|G|_1).

For every a>=0, split the sum at the integer part of log_2(a) when a>1,
and sum a geometric tail when a<=1, to obtain

    sum_(n>=0) min(1,2^(-n)a) <= C log(2+a).

Integrating in h, summing n, and applying LDB2.4 proves (LDN1.2).

No density is in fact necessary for G: define the risk of the two noisy
measures as the total mass of their common part, equivalently the
infimum of error over measurable binary classifiers. The same grid
classifier proof applies. The density formulation suffices for the
stable and Gaussian applications.

## LDN2. Stable noise and changes of scale

An isotropic sigma-stable random vector G, 0<sigma<2, satisfies
(LDN1.1). A direct proof avoids any transition-density theorem: realize G
as the time-one value of its symmetric Levy process. For R>=1, jumps
larger than R/2 occur with probability at most C R^(-sigma). The
independent compensated smaller-jump martingale has second moment at
most C R^(2-sigma), so its probability of exceeding R in norm is at
most C R^(-sigma) by Chebyshev. Symmetry cancels the truncation drift.
Thus P(|G|>R)<=C R^(-sigma), and integration of this tail at R=e^u
proves E log(2+|G|_1)<infinity. This uses only the constant stable
marginal, not variable-coefficient kinetic transition densities.

For any fixed beta>0, the substitution r=h^beta gives

    int_0^1 R(h^beta) dh/h = beta^(-1) int_0^1 R(r) dr/r.

Thus a spatial stable smoothing at scale h^(1+1/sigma) inherits a Dini
label-variance budget directly. Additional observations can only
decrease Bayes risk and expected posterior label variance. This applies
to a full phase observation whenever one of its measurable statistics
is exactly X+h^(1+1/sigma)G with G independent of the original tagged
state. If the observed spatial coordinate instead has center X+hV,
that condition must be separately verified, for example by recovering
and subtracting the transport component from a joint observation. It
does not follow merely by calling the noise marginal stable.

All domination and velocity-weight restrictions in LDB4 remain in force.
These statements neither remove W(V) nor prove the required analytic
comparison of an arbitrary coefficient defect with label uncertainty.
