# The physical-source fine bootstrap at the stronger birth clock

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **PBF-C**, version 1.
Status: exact conditional clock adjustment to PBF, not a global closure.

PBF v1 (`c65ed5b181a2645abd1972f3d22c02e31f07d820`) treated the
proposed birth rate C_b/(tau z). The actual centered Student-reference
construction CBR v1 (`814078e9ba9d8ed1943d40ed4591b8f03121b960`)
currently uses the stronger rate C_b/tau to cancel its complete
terminal reaction. Its physical law, source position, and bit are
still unchanged along each descendant. The following replacements
keep that clock distinction explicit; PBF's other statements are not
silently extended.

## 1. General clock and the correct local interval

If the actual g-weighted birth mass is

    2 beta R^A,  beta=C_b/[tau z^p],  p in {0,1},

the same original-ground propagation and Brier Lipschitz argument give

    R^A_T(z)<=R^0_T(z)+K int_L^z R^A_T(s)ds/s^p.

Therefore

    int_L^M int_T R^A
       <=int_L^M int_T R^0
          +K sup_(L<=s<=M)[(M-s)/s^p] int_L^M int_T R^A.

For p=1, PBF6 uses a small RELATIVE interval M/L-1. For CBR's p=0,
one must instead impose the small ADDITIVE length

    M-L<=1/(2K).

On that interval the augmented fine budget is at most twice the
original fine budget. This is again free of alpha losses, but no
sequence of such restarts may be glued while deleting the child
endpoint faces. At p=0 their critical z-weighted price is potentially
larger than the corresponding band fine integral by the endpoint z.

## 2. The exact future-potential gate also becomes stronger

Retain PBF8's actual weighted future bad-level potential K_T. To
absorb its source contribution at clock p, it is sufficient that

    K_T(s,x,v,i)<=eta z_s^p

on accepted births. Indeed its total cost is then at most
2C_b eta times the augmented fine integral. For the actual p=0
clock this is the UNIFORM bound K_T<=eta, not eta z_s.

Even under the stronger, unproved premise of a pointwise excessive
majorant H_i of the current sharp decoder, PBF16 would only give

    K_T<=C H_i(s)/(alpha) log(M/z_s).

Thus a sufficient H_i cutoff at p=0 would have the stronger size

    H_i(s)<=c eta alpha/[1+log(M/z_s)].

The present prereward H_i does not have that pointwise decoder-majorant
property. A common-output gate can preserve birth balance as in
PBF12, but its rejected source gain remains displayed and unpaid.
The exact birth classifier tradeoff PBF15 is unchanged by the value
of beta and applies equally to CBR's stronger clock.

## 3. What the integrable half-channel coefficient does not imply

The centered source kernel has original-even coefficient O(1/z)
before multiplication by beta. Under CBR's beta=C_b/tau this gives
an effective coefficient O(1/(tau z)), whose physical-time integral
is logarithmic in z. Even the earlier proposed beta=C_b/(tau z)
would give O(1/(tau z^2)), integrable in physical time but unbounded
pointwise near the terminal horizon. Neither statement bounds that
coefficient times an arbitrary native curvature-work density or puts
the full source amplification inside the fixed native control radius.

The local physical-source bootstrap is valid for either clock. The
actual long-band decoder/future-potential payment is still the missing
estimate. This addendum changes no audited bytes in PBF v1.
