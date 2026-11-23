# A uniform large-power budget for the low-feature errors

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **LFB37**.
Status: proved parameter dependence of the native endpoints and the
declared low-feature debits. High-feature current/copy payment remains
open; no new regularity regime is asserted.

## 1. Exact sources and the parameters being varied

Read UPF37, exact `5bd98ebc68f0fb89132bb2345ee0df2d3282945c`,
IPS37, exact `c103119baed43cb1f5f2a570e81fc4090db1ed8b`,
LFC37, exact `7254636af6f7e1bd2ce2bec8d16a02e6d3ea8b66`,
LCP37, exact `a2e3c5c89d39451b0cd822ef9924c5cdfd30816e`,
and PHR37, exact `c3e6befa130e3be442f415fcbaa1b2b8af151597`.
Their full source and audit dependencies are recorded there.
For the optional concentrated observer in Section 5, read revised
MSC37 `cfc014b1dbc46dcd9eca8f52b1e0215c47f1b243` and its full
independent audit in
`audits/potential_audit_many_small_capped_marks.md`, exact
`ef31337675a215ebe04e3f258148e149768b227d`.

Use the unweighted-base objective P=K mu, k=c/p, and mass one.
The physical row box, curvature allowance, horizon T, native
own-height constant M_D, and observer mean/cap parameters are fixed
before varying c,H,p. Thus physical tightness and the normalized
native anchor compact set are structural. The actual law is rebuilt
for its declared objective and parameters; no monotonicity of its
nonlinear risk as c changes is assumed.

Put beta=sigma/2 in (0,1), choose c>=c_0>=2, and later choose
H>=C_0 c. The cutoff used in the NATIVE FINE FACE is

    theta_good=1/c.                                      (B1)

This is different from a fixed feature cutoff theta_* in (0,1)
used for LFC/LCP/PHR. Keep those two roles distinct.

## 2. The UPF fine constants can be uniform as c grows

UPF's exact same-prior split gives the within-color debit at most
c M_D/H. Its plateau mass is at most M_D/H, and its bad opposite
base mass is at most

    M_D/(theta_good H)=c M_D/H.

For H>=c M_D and p log H<=1, Holder raises each of these bad
masses to power 1-p at a cost at most e. Hence the complete bad,
plateau and within-color floor is

    B_bad<=C M_D c/H,                                   (B2)

with C independent of c,H,p. This is a statement about the actual
source mass, not a posterior probability assumption.

For a remaining ordered pair, the original native logarithmic
height inequality and theta_good=1/c give

    p h_i>=q_H log(1/d_0)-1-C_1 c/H,
    q_H=gamma c/H, gamma=c_phi/(2 log 2)>0.                (B3)

UPF's unequal-exponent same-prior Gaussian moment has a constant
depending only on dimension and a fixed noise exponent. Under the
exact scaled cap Gamma_p=p Gamma_*, the own-noise variables
sqrt(p)xi remove p from the physical/snowflaked distance estimate.
The resulting scalar minimization has loss

    (q_H/2)log[2(1+q_H/(2vartheta))].

Choose C_0 so that q_H is below one fixed positive covariance
moment exponent. Then this scalar loss is O(q_H), uniformly c.
For the actual normalized covariance majorant C_obs, one fixed
positive moment and concavity give
E C_obs^(q_H)<=exp(C q_H), again uniformly c. There is no
remaining hidden dependence on theta_good in this calculation:
the good set occurs only as an indicator bounded by one in the
same-prior Holder argument.

Consequently the unfloored gap obeys the explicit uniform estimate

    Zbar(T-tau)<=C M_D c/H
            +C exp(1+C c/H) tau^(gamma c/(sigma H)).        (B4)

All C in B4 are independent of c,H,p and the native classical
stage, for H>=C_0 c and p log H<=1. They may depend on the
fixed structural and observer tuple.

Choose a positive fine age so that the second term is at most c/H.
After also restricting tau_f<=min(T/2,1), one can arrange

    Zbar(T-tau_f)<=C' c/H,
    X_f:=log(T/tau_f)<=C (H/c) log(C H/c).                  (B5)

This sharper age bound follows from the displayed q_H, not from
assuming that a constant previously allowed to depend on c is uniform.

## 3. Coarse face and intrinsic-floor constants

At the saturated native two-atom entrance, u_i=1 on its own atom.
The exponent k=c/p then disappears from the observed arrays. The
IPS coarse Gaussian affinity computation therefore gives

    Zbar(0)>=z_*>0,                                      (B6)

uniformly in c and H and in all sufficiently small p, for a fixed
positive compact normalized covariance band. The native classical
stage is chosen last so that its own birth error times k/H tends
to zero. This is permitted separately for every declared c,H,p;
no uniform stage rate is required.

For the intrinsic floor e=exp(-L_0/p), put B=exp(-L_0). Its
exact comparisons give on the SAME actual law

    Z-2B<=Z_e<=Z+B.                                     (B7)

Choose L_0 once, independently of c,H,p, so that 3B is less than
a fixed small fraction of z_*. Then the coarse/fine separation
remains strict when c/H is small. In an argument with an absolute
calendar-current error, B need not be smaller than 1/H: its actual
fixed contribution is retained in the fine stopping level.

The fixed-parameter source and baseline debits are O(c/H), with
their original row constants. The bounded Euler tests may depend
strongly on p,L_0, but actual-law construction is performed at a
fixed positive stage after these parameters; no parameter-uniform
continuity constant is used to obtain B4--B7.

## 4. An explicit compatible polynomial choice

Fix a feature cutoff 0<theta_*<1 and choose

    1<m<1/beta,       H=c^m.                              (B8)

The fixed-source and within-color floor is O(c/H)=O(c^(1-m)),
which tends to zero. From B5, X_f<=C c^(m-1)log c.

LFC's complete low-feature colored receiving/tangent error has
calendar coefficient at most

    C c^(1-beta)theta_*^(c-1)/tau.

Its integral to the fine face is therefore at most

    C c^(m-beta)theta_*^(c-1)log c ->0.                    (B9)

LCP's low-vector contribution to the literal whole copy has
coefficient C theta_*^c/tau for a fixed IPS observer and a fixed
Young parameter. Its integrated cost also tends to zero.

For PHR's passive-base discrepancy on the native low-feature
source set, its actual mass is at most C/[H(1-theta_*)]. The
calendar bound is C H^(-(1-beta))/tau, so its integrated cost is

    C H^beta/c log(CH/c)
        <=C c^(m beta-1)log c ->0,                        (B10)

where the strict upper inequality in B8 is exactly what is needed.
Fixed headroom coefficients Q_ref and B_extra multiply these
estimates without changing the conclusion. They may not be sent
to infinity without redoing this budget and the actual-law constants.

The separate Cp frozen/colored clock integrates to at most
C p^(1-beta)X_f. After c,H are fixed, choose p sufficiently small
so this is as small as required and p log H<=1. Thus all the
declared low-feature costs, the scalar source/baseline cost, and
the frozen small-p clock have compatible parameter orders for
EVERY sigma<2.

These are budgets for the stated negative errors. They do not
authorize spending a positive source or receiving resource twice
by simultaneously combining two alternative lower bounds.

## 5. Optional many-small-marks observer

The same budget is compatible with MSC's concentrated observer
at a fixed small normalized mean epsilon>0. Choose

    A=epsilon/(L log c),

for c sufficiently large and fixed L>0. MSC supplies uniform
positive/inverse covariance moments and a uniform positive coarse
band as A decreases. Thus B4--B6 and the PHR base bound remain
uniform in this cap choice.

The literal copy intensity introduces the explicit factor
(epsilon/A)^(1-beta)=(L log c)^(1-beta) in LCP's low-feature
copy error. It is only a logarithmic factor, so theta_*^c still
makes its integral vanish. MSC's complete bad-covariance copy
debit is

    eta_A/tau,
    eta_A<=C (L log c)^(1-beta)c^(-c_1 L),

with c_1>0 structural. Choose L so c_1 L>m-1, for instance
c_1 L>m+1. Then eta_A X_f tends to zero as well. The rough
small-p clock has the fixed factor epsilon^(-beta), and p is
chosen afterward as in Section 4.

This optional use does not assume that the physical row knows
the good covariance event. It uses only MSC's already proved
unconditional bad-copy bound and moment/coarse estimates. Its
nonlinear good-covariance copy comparison is still a separate
unproved premise.

## 6. Remaining high-feature obligations

The resulting legal order is: fix the physical/source tuple and
observer mean, fix L_0 and theta_*, choose m in B8, choose c large
and H=c^m, choose the optional cap A, then choose p and finally
the native classical stage (and any required covariance floor
below p times the fine intrinsic covariance scale).

This note does NOT bound the high-feature passive-base discrepancy,
the selected signed material price pi*c_z, or the high-vector
literal copy from LCP. It also does not prove the complete nonlinear
joint-floor/copy comparison required by MSC. It establishes that
the verified low-feature terms can be removed within a consistent
all-order parameter budget, leaving those exact same-law terms
as the substantive current problem.
