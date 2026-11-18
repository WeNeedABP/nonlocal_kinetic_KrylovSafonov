# Independent audit of WRD28 v2

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: notes/receiving_wide_row_near_cap_true_source_ratios.md.
Exact candidate blob: ae05db6c8808e79b242e127732bca2763afa2188.
Verdict: **NO_GAP_FOUND in the stated sender, continuous-receiver, and terminal marked-event scope.**

This audit does not close the moving Gaussian entropy current or replace
marked receiving weights by their senders.

## 1. The same law and the selector sign

I read the complete candidate and reconstructed its use of SBR28 v1
9cebeda3f0951d201b2f6ed53ee7a56c8be97306, CER28 v2,
and NTE28 v1 2e852ea208ba6e584b5c29e85033314994668c4b.

SBR's selector is one-sided: psi_+(r)=0 for r<=0. Thus a positive
D_g gives q=q_lo exactly, despite the smooth approximation on the
opposite sign. The selector loss there has already been included in
the deterministic barrier. Dividing SBR15 by delta gives WRD1 with
all physical marks and the actual original comparison row retained.

Version 2 uses the stronger direct shifted-field identity. At every
active sender u=(delta-g)/delta, the original inequality gives
Tu>=L_k g/delta, hence
(Tu)_- <=Lambda/(2delta) integral (D_g)_- nu.
WRD1 then gives exactly Lambda/(q_hi-Lambda) times the actual drift.
This no longer requires u>=1/2 or a zero hinge remainder. At an inactive
zero feature its positive-part material derivative has no negative
part, with the stated one-sided/Tanaka convention. I independently
checked this strengthening against SBR13--15.

## 2. Directional drops and predictable hazards

For a directional drop ell>=2d, the opposite receiver is at most one,
so D_u<=d-ell<=-ell/2. Consequently D_g>=delta ell/2>0 and the
directional jump rate is q_lo. The complete paired drift has its
factor 1/2, giving
q_lo integral ell 1_{ell>=2d} nu
 <=4q_lo/(lambda-q_lo) dK/dt.
No extra directional factor is missing.

If the drop crosses level a, then ell>=a-d as well as ell>=2d.
Their maximum is at least 2a/3. Division by that lower jump size gives
WRD5's hazard. Optional sampling of the actual stopped bounded
submartingale gives E K<=E d_0 and, before the threshold,
E[K_tau-K_s|F_s]<=d_s<a. These prove both the unconditional and
conditional event bounds. Initial bad points are not charged to a
future compensator.

## 3. Continuous threshold receivers

On the active branch d=g/delta, CER applies to the actual classical
field. Its continuous record measure is dominated by (Td)_+ dt;
the regular-level non-creeping input is retained, including sigma=1,
and the sigma<1 finite-variation case is covered.

For the one fixed genuine future submartingale X, CER's averaged
true-receiver formula and WRD3 give WRD7. NTE uses the stopped
continuous compensator with remaining budget B=2eta and mean at most
epsilon. Its bound is
E integral X dK <=4eta m Ent+2m epsilon.
Multiplication by r_cont/eta yields WRD8 exactly. This operation does
not require X to be a new posterior at each source time, and the
candidate explicitly leaves such a moving-optimizer identification open.

## 4. Large marked receivers and the actual clock

The marked event is measurable at its true stopping time, so optional
projection gives E[X_tau 1_L]<=E[X_H 1_L]. The entropy variational
inequality with b 1_L gives WRD10. Taking b=log(1/P_L) gives the
displayed log 2 bound; Holder gives WRD12. These concern actual
receiving events and do not assert a sender-weight domination.

The normalized event-martingale test has terminal entropy
log(1/P_L) and receiving mass one. It correctly disproves a generic
P_L(Ent+1) replacement, without claiming that it is necessarily a
Gaussian Euler test.

The concave-deficit large-jump estimate is the tangent inequality
(d+ell)^theta-d^theta<=theta d^(theta-1)ell. Its remaining receiver
qualification is retained. At d=0 it is an extended upper bound, not
a finite scale assertion.

The linear PKC continuation has its full q_hi/q_lo clock. The products
gamma_lin r_cont and gamma_lin r_jump are exactly as displayed and do
not vanish in the wide-row limit. The candidate does not substitute
the nonlinear Euler homogeneity clock for this fixed phase-test clock.

## 5. Audit conclusion

All factors, normalizations and law/stop conventions used in WRD1--12
check. The useful new conclusion is the complete continuous-receiver
fixed-test payment. The marked receiver and moving-current bridges
remain explicit mathematical obligations.

Fixed project deadline: 2026-11-18 04:39:15 UTC.

Exact prior audit is preserved in ../versions/product_audit_wide_row_near_cap_receivers_v1.md,
blob 7b3fee10baf4d0a0ef8160c92433500770188811.
