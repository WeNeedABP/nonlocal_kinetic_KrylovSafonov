# Final continuation probe: color defects for the even refreshed gain

Date: 2026-11-09 UTC. Author: root.
Status: **late derived candidate; not independently audited or included in the 99 reviewed records**.

The last calculation suggests that CFR's pre-copy color alignment extends
directly to ERN's even gain. This remains a continuation probe until its
conditional measures and native trace are checked against the exact sources.

Keep ERN's actual cohort M, gain K, refreshed measure N=MJ, flux Fcal and
production Gcal. Write beta=N_1/N at (c,s,x,y), and b for the original
phase posterior. Since beta is the conditional mean of b under M K,
conditional least squares gives the candidate inequality

    int M(dz) K(v,y) |b(z)-beta(s,x,y)|^2 dy
       <= int M(dz) K(v,y) |b(z)-b^tr(s,x,y)|^2 dy.

Its age integral should therefore be at most D by ERN1 and domination by
the actual single receiving channel. No copy posterior occurs here.

Define E_F=Fcal_1-beta Fcal and E_G=Gcal_1-beta Gcal. Formal conditioning
under that same gain gives

    E_F = int v K(v,y)(b-beta) M(dv),
    E_G = int (L_q^v K)(v,y)(b-beta) M(dv).

Because int K(v,y)dy=kappa(v), the same q_*=min(2,d+sigma)>1 as CFR
gives int |v|^q_* K(v,y)dy <= C. Hölder on the complete age/source/receiver
measure would yield

    int ||E_F||_TV dc <= C(Ap)^(1/q_*) D^(1-1/q_*).

ERN4 gives |L_q^v K|<=C K, hence the analogous reaction discrepancy
would be bounded by C sqrt(ApD). The resulting two-color continuity
system is ERN7 with E_G-div_x E_F as the color defect.

This argument must be checked with the actual receiving version and
observed birth coordinate, and with the original full row in production.
It has not received a separate written audit in this window. Even if
valid, it controls only the color discrepancy before copying: the common
rough flux, its observed covariance, and ERN9 remain open. In particular,
Fcal is not yN, and no renormalization of beta is justified.

Exact inputs: ERN source 925e0cfa0a573dad110e80a968e440b4c627c9c2;
CFR source 02185e35f4e597933a3e33d227b5e1d211bf8cdb.
