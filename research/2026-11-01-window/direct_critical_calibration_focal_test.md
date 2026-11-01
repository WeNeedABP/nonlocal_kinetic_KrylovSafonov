# Critical calibrated packets can have a singular spatial focal law

Date: 2026-11-01. Author: `/root/direct_route`.
Status: exact actual-law countertest to extending CMS to a
uniform pointwise Fourier gain at its critical exponent;
independent audit PASS in `direct_critical_calibration_focal_audit.md`.
This is a single-focus instance of the inherited focal geometry,
not a counterexample to the requested Holder theorem. The
inherited `focal_kernel_exact_holder.md` in fact proves the
Holder conclusion for its focal coefficient class.

Fix 0<sigma<2, p=1+sigma, a0>epsilon>0, and a terminal
time T>0. Let M_j tend to infinity sufficiently supergeometrically
that the mark shells below are disjoint and all time windows lie
inside (0,T). Put R_j=M_j^p. Fix 0<c<C<infinity and a
smooth even nonzero profile 0<=psi<=1 supported in 1<|u|<2.
Use ONE coefficient

    k(s,x,v,w)=a0-epsilon sum_j
       1_{c M_j^(-sigma)<T-s<C M_j^(-sigma)}
       psi(M_j w) cos(R_j x+R_j(T-s)v).              (CCF1)

Disjoint mark shells give a0-epsilon<=k<=a0+epsilon and
per-mark Fourier variation at most epsilon. This is Borel in
time and increment-even. Finite-shell interlacing followed by
the summable velocity-C2 generator tail
sum_j M_j^(sigma-2)<infinity supplies an actual kinetic law
from the phase origin, as in HPS/TIP. It is also exactly a
single-focus coefficient depending on x+(T-s)v.

Every active Fourier write obeys the critical calibrations

    |m| |w| <=2C,
    |n| |w|^p <=2^p,
    |n| <=c^(-p)|m|^p.                              (CCF2)

Thus it lies at a=p in the growth assumption of CMS, and
also satisfies the natural mark-only critical scaling. These
constants are independent of j.

All Fourier words of the negative-cosine coefficient are
nonnegative. At terminal frequency (R_j,0), the free backward
flight at elapsed time h has (Xi,Eta)=(R_j,R_j h). One of
the two jth writes is exactly

    (n,m)=(-R_j,-R_j h),

which sends this state to (0,0). The rest of the free
backward interval then has reward one. Consequently the
single-interaction word alone gives

    f(T,R_j,0)
       >=(epsilon/2) integral_(c M_j^-sigma)^(C M_j^-sigma)
          exp[-a0 c_sigma R_j^sigma h^p/p]
          M_j^sigma Q(R_j h/M_j)dh
        =(epsilon/2) integral_c^C
          exp[-a0 c_sigma z^p/p] Q(z)dz
        =:c_* epsilon>0,                            (CCF3)

where Q(z)=integral(1-cos(zu))psi(u)|u|^(-1-sigma)du.
The constant is strictly positive. This lower bound is exact
and independent of j; no finite-word truncation error or
asymptotic independence is used.

Since R_j tends to infinity, the spatial law at T is not
absolutely continuous. More precisely, its singular component
has mass at least c_*epsilon: the Fourier transform of its
absolutely continuous component vanishes at infinity, while
that of a singular component is bounded by its total mass.

This proves that a uniform pointwise spatial Fourier-power
extension of CMS to a=p is false, even for one actual
stable-comparable coefficient with all the critical
calibration constants fixed. Time-integrated occupation
estimates remain possible and are the appropriate next
question. The example is consistent with the inherited
single-focus occupation gain and with the actual focal
Holder theorem; a singular forward marginal at one terminal
time is not by itself a backward-regularity obstruction.
