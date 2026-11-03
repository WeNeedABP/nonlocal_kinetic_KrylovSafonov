# A paid band at a logarithmic inflation of the characteristic amplitude

Date: 2 November 2026. Author: `/root/entropy_gate`.
Status: complete auxiliary derivation; independent audit requested.
The root independently derived the same logarithmic wedge and its
exponent condition. The exact characteristic surface is not crossed.

Dependencies: ASR at `00fc07d6a6c2241bb925f5e116b475342fe3c754`,
ISR at `3657e4cd5157a508cff5c0d28e8197c9131e856d`, and HCT5 at
`3ef54b65fbe7918bba6f1510718d269112249297`. All observations below
use the same actual process and hidden shear `X_t+hV_t`.

## LIW1. The near-characteristic upper surface

Write `kappa=1+sigma`, `S=log(1/h)` and

`L(h)=A h^kappa/kappa`,
`F(S)=S^k`,
`U(h)=L(h)F(S)`,
`W(h)=U(h)-L(h)`.

Choose one admissible HCT exponent `beta>1/2`, a weight exponent
`0<eta<beta`, and an inflation exponent

`k>1+eta-beta`.                                      (LIW1)

For all sufficiently small fixed H and `0<h<=H`, we have `L<=U/4`,
`U<=C_0 h^sigma` and

`W'/W = [kappa-k S^(k-1)/(S^k-1)]/h`,
`kappa/(2h)<=W'/W<=2kappa/h`.                        (LIW2)

The first assertion follows from `S^k` tending to infinity; the second
from `h S^k` tending to zero. Thus the ENTIRE amplitude interval
`[L(h),U(h)]` lies in the already audited HCT5 wedge. The upper amplitude
is now only a power of `log(1/h)` larger than the natural kinetic
amplitude, rather than a power of h larger.

Retain ASR's compact spatial cutoff chi, localized risk `r_chi`, actual
nonnegative half-band debit `e_chi`, and localized residual risk response
`T_chi`. Define

`G(t,h)=W(h)^(-1) integral_(L(h))^(U(h)) r_chi(t,h,a) da`,
`J(t,h)=integral_(L(h))^(U(h)) T_chi(t,h,a) da`.

The same exact Leibniz calculation as ASR4 gives

`D0 G+(W'/W)[r_chi(t,h,U)-G]=-J/W`,                 (LIW3)

and the already paid localized monotonicity error gives

`r_chi(t,h,U)-G>=e_chi(t,h,U)/3-C U Q^(-sigma)`.    (LIW4)

The lower face still cancels exactly because `L'=A h^sigma`.

## LIW2. Response and a genuine weighted upper-band budget

Work in the legal sharp window

`S_H<=S<=1/alpha`, where `S_H=log(1/H)`.

HCT5 gives uniformly over the present amplitude interval

`integral_0^T r_chi(t,h,a)dt<=C_Q S^(-beta)`.        (LIW5)

The same Cauchy--Schwarz calculation in `dt da/a` as ASR5 gives

`integral_0^T |J|/W dt
 <= C_Q/[h F(S)] sqrt(log F(S)) S^(-beta)
  + C_Q/[h F(S)] sqrt(log F(S)) S^(-beta/2) U^(1/2)
  + C_Q h^sigma`.                                 (LIW6)

The absolute response may be kept inside the amplitude integral. The
second term is the actual localized amplitude-telescope error, not a
discarded global-risk substitution. It is

`C_Q h^(kappa/2-1) S^(-(k+beta)/2) sqrt(log S)`,

up to fixed constants, and is integrable in dh with every fixed
logarithmic weight. The cutoff term in LIW4, after multiplying by
`W'/W`, is `C_Q h^sigma S^k`, also integrable.

Multiply LIW3 by `S^eta` and integrate on `[0,T] x [h0,H]` with
`log(1/h0)<=1/alpha`. The directed faces and their signs are exactly
those of ASR6. The weight derivative costs

`C_Q integral_(S_H)^infinity S^(eta-1-beta)dS
 <= C_(Q,eta) S_H^(eta-beta)`.                     (LIW7)

The initial-time face is bounded by `C integral_0^H S^eta dh`;
the upper-horizon face by `C_Q S_H^(eta-beta)`. The terminal-time and
lower-horizon faces are favorable. The principal response cost is

`C_Q integral_(S_H)^infinity
             S^(eta-beta-k) sqrt(log S)dS`,

which is finite by LIW1 and bounded by

`C_Q S_H^(1+eta-beta-k) sqrt(log S_H)`.

All remaining displayed errors have an exponentially decaying factor
in S. Consequently, for some fixed `epsilon_0>0` (for example any
`epsilon_0<=min(1/2,kappa/4)` after enlarging constants),

`integral_(h0)^H integral_0^T
       S^eta e_chi(t,h,U(h)) dt dh/h
 <= C_Q [ S_H^(eta-beta)
          +S_H^(1+eta-beta-k) sqrt(log S_H)
          +H^epsilon_0 ]
 =: B_(Q,eta,k)(H)`.                              (LIW8)

The bound is uniform in alpha and h0 in the stated window, and
`B_(Q,eta,k)(H)->0` as `H->0`. In particular `h0=alpha^p`, for fixed
`p>0`, is allowed for small alpha. This is an actual positive debit at
the single matched hidden shear and upper amplitude U(h).

## LIW3. Critical square-root summability at this observation

Since `beta>1/2`, choose

`1-beta<eta<beta` and then `k>1+eta-beta`.             (LIW9)

One may always choose `k>1`; the more precise tradeoff in LIW9 also
permits smaller positive k. Cauchy--Schwarz in `dt dh/h`, using LIW5
and LIW8, gives

`integral_(h0)^H integral_0^T
         sqrt(r_chi(t,h,U)e_chi(t,h,U)) dt dh/h
 <= sqrt(B_(Q,eta,k)(H))
       [C_Q integral_(S_H)^infinity S^(-eta-beta)dS]^(1/2)`
` <= C_Q sqrt(B_(Q,eta,k)(H))
                S_H^((1-eta-beta)/2)`.             (LIW10)

Thus the genuinely critical coefficient `1/h` is summable at the
inflated observation. The actual entire residual response has the
smaller coefficient `C/[h S^k]`, by ISR6, and its cutoff error is
`C h^sigma Q^(-sigma)`. Its absolute integral is paid as well.
This conclusion uses a matched local risk and debit, not HCT's local
risk inside the global version of ISR.

ASR7's constant-noise restart is valid at every U and gives

`D_chi(t,h,U)<=C e_chi(t,h,U)/U+C Q^(-sigma)`.

Hence LIW8 also pays the normalized differential energy

`integral_(h0)^H integral_0^T S^eta U(h)D_chi(t,h,U) dt dh/h`.
                                                               (LIW11)

Equivalently, since `U=(A/kappa)h^(sigma+1)S^k`, it pays

`integral_(h0)^H integral_0^T S^(eta+k)
                   h^sigma D_chi(t,h,U) dt dh`,

up to the displayed integrable cutoff cost and fixed constants.
These formulas deliberately retain their different dh and dh/h factors:
LIW11 does not assert an additional `1/h` budget for the *physical*
projected energy `h^sigma D_chi` at this smaller amplitude.

## LIW4. The characteristic trace is still a distinct obligation

Let `Delta(t,h)=r_chi(t,h,U(h))-r_chi(t,h,L(h))`. The exact two-surface
identity is

`D0 Delta = T_chi(t,h,L)-T_chi(t,h,U)
                         -W'(h) partial_a r_chi(t,h,U)`.       (LIW12)

The upper differential energy in LIW12 is paid by LIW11, including the
localized derivative correction from ASR3. But `D0 Delta` is still a
derivative of the band risk. The smallness of Delta in integrated L1
does not bound the total variation or absolute response represented by
that derivative. Replacing `D0 Delta` by zero would assume the missing
characteristic trace.

Even a signed rectangular-tail bound for the natural response is not
a new consequence of LIW12: it already follows directly from
`D0 r_chi(t,h,L)=-T_chi(t,h,L)` and the actual risk faces. Such a bound
must not be promoted to absolute current integrability or to a
fixed-H contraction as alpha tends to zero.

The new paid result is the band, critical square-root product, and
normalized energy at `U=L[log(1/h)]^k`. The natural amplitude L remains
characteristic. No full-phase vertical-energy transfer, no normality of
a singular restricted current, and no resolution of the unrestricted
Hölder theorem is claimed.
