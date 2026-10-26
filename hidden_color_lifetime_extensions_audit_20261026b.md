# Audit of robust and local hidden-color lifetime bounds

Date: 2026-10-26. Auditor: /root/clock_hessian.
Read HCL robust_hidden_color_lifetime_20261026b.md,
df3b22b442f09195050dfe773ab04297d6542513, and
LHL local_hidden_color_lifetime_20261026b.md,
26dbe8010fa708e4696c742567755dbdf8661c14, in full.
Verdict: NO_GAP_FOUND in their explicitly stated scopes.

HCL's uniform closeness hypothesis applies at BOTH the original and
receiving states. Each ATC plateau discrepancy of size epsilon therefore
retains at least epsilon/2 after two errors of size epsilon/4. The
original stable-kernel lower bound gives the same pointwise energy scale.
The backward square-Ito identity has the correct sign: energy equals
the endpoint square difference plus twice the source-color integral,
and is bounded by 1+2M E tau. Combining with the lower bound and Jensen
gives the stated lifetime. The original-target change of variables
F(r,y,v)=f(t_star-r,-y,v) has the displayed backward sign.

LHL removes the global velocity closeness requirement. For r>=10/M_H,
the selected increments have absolute velocity size at most 1/2; from
prestates |v|<1/2 both endpoints lie in |v|<1. Their spatial base is
unchanged, so no exterior spatial closeness is used. Integrating from
r_0 gives the positive-part difference of tau powers. The inequality
(t-r_0)^p<=t^p-r_0^p for p>1 and Jensen yield the additive r_0 term in
the mean-duration bound. If T<r_0 this is merely the trivial time bound.
The current estimate follows by the already checked FHP bound per alive
unit time on each selected band.

I proposed the localization step, so this is a proof verification rather
than an independent discovery of that idea. The notes correctly require
the actual stopped source identity and retain the triggering exit value.
They do not infer a generic source-energy estimate after silently killing
exits, nor do they assert that all large currents imply this pattern.
