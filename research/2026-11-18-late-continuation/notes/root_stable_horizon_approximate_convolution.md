# An approximate stable horizon factor, with its error retained

Date: 2026-11-18 UTC. Author: `/root`.
Identifier: **HCA31**, version 2.
Status: proved observer comparison; independent audit requested.
No actual-history signed-current or source-law estimate is inferred.

HCO31 v1, blob `d065bb537ecbce9968c9ec7150cf27f473242eae`, excludes
an EXACT independent additive factor from increased-amplitude early
stable noise to a longer kinetic horizon. The obstruction does not
exclude an approximate factor. The following bound quantifies one
such factor and records the error that prevents treating it as exact.

## 1. Full stable laws and the proposed factor

Keep HCO's laws P_r on R^(2d), whose jumps are `(-u w,w)` for
0<u<r and whose full Levy intensity is `a|w|^(-d-sigma)dw du`.
Let P_(kappa,r) multiply the intensity by kappa>1. For R>=r>0 let
P_(r,R) be the independent increment law from the time interval
(r,R). Thus exactly

    P_R=P_r*P_(r,R),
    P_(kappa,r)*P_(r,R)=P_R*P_(kappa-1,r).              (HCA1)

For every `0<beta<min(sigma,1)` there is C, depending only on
d,sigma,a,beta, such that

    ||P_R-P_(kappa,r)*P_(r,R)||_TV
       <=min(1,C (kappa-1)^(beta/sigma)(r/R)^(beta/sigma)).
                                                               (HCA2)

Here TV is one half the L1 distance of probability densities.
At R=r the interval law is a point mass; the estimate retains the
same meaning. Nothing in HCA2 asserts an exact convolution ordering.

## 2. Proof from actual independent noise and L1 translations

FSO31 v3,
`root_full_stable_observer_mass_padded_current.md`, blob
`886f185b8dce8a461e410146edb7e2fae466f03c`, Section 2 proves
that the full kinetic stable density p_1 belongs to W^(m,1) for
every finite m, by its positive Gaussian-subordinator mixture.
The reflected spatial sign here changes none of those norms.
Its scaling is

    p_R(z)=det(S_R)^(-1)p_1(S_R^(-1)z),
    S_R=diag(R^(1+1/sigma)I_d,R^(1/sigma)I_d).

The L1 translation inequality consequently gives

    ||p_R(.-z)-p_R||_1<=C min(1,|S_R^(-1)z|).           (HCA3)

Let Z have law P_(kappa-1,r). Full stable scaling gives

    Z law=(kappa-1)^(1/sigma) S_r Z_1,

where Z_1 has law P_1. Its beta moment is finite. For r<=R,

    ||S_R^(-1)S_r||=(r/R)^(1/sigma),
    E|S_R^(-1)Z|^beta
       <=C (kappa-1)^(beta/sigma)(r/R)^(beta/sigma).     (HCA4)

Average HCA3 against this genuine Z, use
`min(1,t)<=t^beta` for 0<beta<=1, and apply HCA1. This proves
HCA2, including every receiving tail. The finite beta moment is
essential; no first moment is imposed when sigma<=1.

The exact FSO file was read and its blob checked for this note;
the proof uses its explicit W^(1,1) and stable beta-moment statements.

## 3. What arbitrary tagged priors can inherit

Convolution contracts TV. Hence the same bound holds uniformly
after convolving both sides of HCA2 with ANY probability prior.
It also holds for the joint observation/tag distributions obtained
from any two nonnegative tagged priors of total mass one, applying
the same independent observation to each tag. No regularity of the
physical priors or physical transition density is required.

For binary tag I, write E=H(I|observation), with natural logarithms.
If two such joint laws have TV distance e<=1/2, then

    |E_1-E_2|<=e log 2+h_2(e),                         (HCA5)
    h_2(e)=-e log e-(1-e)log(1-e).

Indeed their common submeasure has mass 1-e. Decompose each law
as this same normalized common part with weight 1-e and its own
residual with weight e. Conditional entropy is at least the weighted
component conditional entropies and at most that quantity plus
the binary mixture entropy h_2(e). Each residual conditional
entropy lies between zero and log 2, proving HCA5. For larger e
the trivial bound log 2 suffices.

Thus approximate convolution monotonicity for a conditional-entropy
FACE is available with its explicit error. This is not a derivative
bound for the current and not a bound for a coefficient-indexed
weighted power functional with unbounded densities.

## 4. The remaining horizon-clock error

If one sets R=L r with FIXED L>1 and kappa>1, the error in HCA2 is
controlled by `C (kappa-1)^(beta/sigma)L^(-beta/sigma)`, independently of r. An
attempt to replace an exact logarithmic telescoping identity by
this estimate on every age r in [r_f,H] would therefore have the
available error bound

    C (kappa-1)^(beta/sigma)L^(-beta/sigma) log(H/r_f),   (HCA6)

or its conditional-entropy continuity analogue. That certificate
does not vanish as r_f decreases to zero at fixed L. Choosing L
to grow might improve this error, but changes the compared horizon
and the endpoint terms; those costs have not been paid here.

HCA6 is a limitation of this direct error summation, not a lower
bound on the true discrepancy or an impossibility theorem for
another telescoping argument. HCO and HCA together distinguish the
exact obstruction from the approximate comparison that survives.
The original-law PES/CRV history gate remains open.

Version 1, blob `35ebccf7eb73f53f98b76177d35815d867721b94`, is
preserved in `../versions/root_stable_horizon_approximate_convolution_v1.md`.
Version 2 explicitly retains the fixed amplitude factor in HCA6;
the comparison and continuity proofs are unchanged.
