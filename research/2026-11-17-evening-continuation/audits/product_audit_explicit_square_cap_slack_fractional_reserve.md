# Independent audit of ECS28 explicit square-cap constants

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: notes/root_explicit_square_cap_slack_fractional_reserve.md,
ECS28 version 1, git blob 8b3374ca86c29596af140f8a53919350cdd5a0e3.
Verdict: **NO_GAP_FOUND in the stated quantitative auxiliary scope.**

## Reconstructed scalar minimum

For fixed t>=0, the branch boundary is
q_*=ell/(exp(t)-1). On the first branch the value
2q(cosh(t)-1) increases with q. On the second branch the value
2ell-ell(2+ell/q)exp(-t) has derivative
ell^2 exp(-t)/q^2>0. The two values agree at q_*. Thus the infimum
over the entire allowed q interval is attained at q=ell, including
when only one branch occurs. This independently gives ECS2.

At t>=log(3), ECS2 is at least ell. Integration of the two tails gives
2ell/[sigma(log(3))^sigma], exactly ECS3. The near-zero branch is
quadratic, so no nonintegrable origin term is hidden.

## Reconstructed cap perturbation and explicit threshold

For the coordinatewise cap projection, let
d=(x-min(x,1))+(y-min(y,1)), with 0<=d<=2eta.
The receiving exponential-square contribution decreases under the
projection. The remaining change is bounded below by

    -2q d +2ell(|D|-|D-d|)
                       >=-2(q+ell)d>=-4(U+ell)eta.

This proves ECS4. Minimizing after dropping the nonnegative absolute
curvature term gives the exact unrestricted quadratic value
-2q(cosh(t)-1), so the small-t comparison in ECS5 is valid. The coarse
constant 4(U+ell) is larger than needed.

Directly splitting at |t|=sqrt(eta) gives

    int min(t^2,eta)|t|^(-1-sigma)dt
       =2 eta^(1-sigma/2)[1/(2-sigma)+1/sigma]
       =4 eta^(1-sigma/2)/[sigma(2-sigma)].

Hence ECS6 follows with its stated factor 16. Substitution of ECS7
makes this subtraction at most ell/[sigma(log(3))^sigma], which is
at most I_0/2 by ECS3. This proves both inequalities in ECS8. The
threshold is positive for every fixed sigma in (0,2); its degeneration
as sigma approaches 2 is declared and acceptable.

## Reconstructed full Gaussian damping and source normalization

For -2<=D<=2,

    C_D=-2q-2qD+2ell|D|>=-6U.

Using T_b=exp(-b/2)T_0+(1-exp(-b/2))C_D and h_eta<=2ell gives

    T_b>=h_eta-(2ell+6U)min(b,1).

This is valid even when h_eta is negative. It retains all large marks;
there is no cutoff-dependent exponential factor. The stable projection
coefficient in ECS10 is exactly NFS11, with coefficient 1 in d=1.
The complete native power current has the additional g u^2/2 factor,
which ECS correctly states.

## Scope retained

The estimate requires the actual SAC row and its strict absolute
paired-curvature drift. It applies only at senders
u>=delta/(1+eta_*). It gives a fractional score reserve, not a Gaussian
quadratic Fisher fraction. It does not estimate the actual low-amplitude
source contribution or replace the near-cap moment by a full moment.
No native whole-strip propagation or target resolution is asserted.

The audit reconstructed the proof from the candidate and NFS28; no
numerical computation or external source is needed for these exact
finite-dimensional and one-dimensional integral identities.
