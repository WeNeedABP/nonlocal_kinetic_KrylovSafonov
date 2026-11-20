# The power-Young selector retains a structural ellipticity floor

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **PYF34**.
Status: proved improvement of PYR34's row range. It removes the degenerating lower floor at the cost of a smaller fixed common-action reserve. The native source-constraint interface remains open.

Exact source: PYR34 **5992b3413edfc683ba03bc8eb31ed1b5f5eef694**, independently audited at **15bb395063c877537cd15fb635b3e05d838c7f10**. PYG34 **aba36a51aa70dbd89675c1b0aa60125e7cca4e0f** records the still relevant deficit-rate/height cost. Neither source is overwritten by this improvement.

## 1. Optimize over a fixed nondegenerate interval

Retain PYR's common incoming carrier, actual capped heights, original row lambda<=k<=Lambda, and definitions A,S,e,b_H. Set

    eta=1/(p+1),  s=S/A,  ell=lambda/2,
    F(q)=(p+1)q^eta k^(1-eta)S-(q+pk)A.

PYR4 says that the genuine original-source-subtracted action q e-k b_H is at least F(q). The scalar function F is concave in q. Its maximizer over [ell,k] is

    q_fix=min(k,max(ell,k s^((p+1)/p))).           (F1)

Thus the row is even, measurable, and satisfies the STRUCTURAL bounds

    lambda/2<=q_fix<=k<=Lambda.                   (F2)

## 2. Two admissible comparisons avoid the crude clamping loss

If s>=1, F(k)=(p+1)kA(s-1)>=ell(p+1)(S-A).

For s<1, the choice q=k gives exactly

    F(k)-ell(p+1)A(s-1)
       =-(k-ell)(p+1)A(1-s).                    (F3)

The other admissible choice q=ell gives

    F(ell)-ell(p+1)A(s-1)
       =[(p+1)ell^eta k^(1-eta)-ell(p+1)]A s
          -p(k-ell)A
       >=-p(k-ell)A.                            (F4)

The bracket is nonnegative because k>=ell. Since the maximizer F1 is at least both choices, F3--4 prove

    q_fix e-k b_H
       >=ell(p+1)(S-A)-C Lambda A min(p,(1-s)_+). (F5)

This is not the earlier estimate obtained by bounding the loss of raising q_Y by its rate. The larger floor is paid by reducing the comparison reserve from lambda to ell before optimizing the bound.

## 3. Complete original stable integration

PYR7--8 give

    (1-s)_+<=min(C h^(-2/sigma)|w|^2,1),
    int min(p,C h^(-2/sigma)|w|^2)nu(dw)
                                  <=C p^(1-sigma/2)/h.

The exact common-action comparison PYR12 then yields

    int mu int [q_fix e-k b_H]nu
       >=ell chi_(p,U)A_0(h)-C p^(1-sigma/2)E_h/h, (F6)

where

    chi_(p,U)=(1-p)/(1+p)(1+U^p)^(-2p/(1+p)).

For one fixed positive band h0<=h<=H_t, aggregate A,S,e,b_H first and apply the SAME selector F1 to their age integrals. This gives one physical row and

    int mu int [q_fix e_bar-k b_bar]nu
       >=ell chi_(p,U)int_(h0)^H_t A_0(h)dh
          -C p^(1-sigma/2)h0^(-1)int_(h0)^H_t E_h dh. (F7)

Thus a fixed triangular observer amplitude b<ell can be compared with this reserve once chi is close enough to one. No degeneration of the physical lower row bound is needed for that comparison.

## 4. What remains unchanged

The selector still satisfies q_fix<=k and has the same deficit bound as PYG:

    int(k-q_fix)nu<=C p^(-sigma/2)/h0.

Therefore the available own-height Gronwall dependence and the linear-penalty sender cost remain. F7 does not make this row feasible for GST's mean-height constraint or GBC's birth constraint on a separately constructed flow. It also does not sign the tested controlled-source term merely because an untested birth constraint is available.

This improves the instantaneous/fixed-band action theorem and removes one material row-range issue. A complete source-compatible age balance is still required.
