# Independent audit of PYF34's structural-floor improvement

Date: 20 November 2026. Auditor: `/root/native_challenge`.
Candidate: `../notes/duality_power_young_selector_with_structural_floor.md`,
exact Git blob **2fb55610097e66ab5d7b0111e78a1566f5b03240**.
Verdict: **NO_GAP_FOUND in the stated common-carrier one-age/fixed-band scope**.

I read the complete candidate after auditing its full PYR34 source
**5992b3413edfc683ba03bc8eb31ed1b5f5eef694**, audit
**15bb395063c877537cd15fb635b3e05d838c7f10**.

The scalar F(q) is concave, with its unconstrained maximizer
k s^((p+1)/p); clipping it to [ell,k] is exact. For s<1 the two
admissible endpoint comparisons are respectively
`-(k-ell)(p+1)A(1-s)` and at least `-p(k-ell)A`.
Their better value gives F5, with no extra constant floor-rate
loss. The nonnegative bracket in F4 follows directly from k>=ell.
For s>=1 q=k supplies the full ell comparison reserve.

The integrated error remains PYR's
p^(1-sigma/2)E_h/h, and the scalar power-Bregman coefficient is
unchanged. Integrating all age-dependent quantities BEFORE choosing
the clipped maximizer preserves the single-row condition in F7.

The true row lower bound is now lambda/2, independent of p.
Consequently its common-action reserve can be compared with a
fixed observer amplitude. This removes the earlier degenerating
row issue. It does not remove the original source constraint:
q_fix<=k still has the same p^(-sigma/2) deficit-rate bound, and
neither the mean-height nor the full-birth constraint follows from
the scalar action inequality. The candidate retains this scope.

