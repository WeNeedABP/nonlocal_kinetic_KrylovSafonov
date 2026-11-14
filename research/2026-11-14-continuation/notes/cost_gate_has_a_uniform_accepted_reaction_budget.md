# The cost gate has a uniform accepted reaction budget

Date: 2026-11-14 UTC. Author: /root/repo_setup, following a
corollary proposed independently by /root/covariance_gate.
Abbreviation: **PCA**, version 1.
Status: proved consequence of MCF and PCL; no new closure claim.

Keep MCF's mean-cost gated conservative population and let
E_initial(T) be the complete original-q fine cost of its initial
colored population. The exact inputs are

    int_J E_initial(T)dT<=C,
    e_0(t,T)+e_1(t,T)<=C[E_initial(T)/P+1],
    T_acc(T,z)<=T_chi(T,z)<=C P/z.                    (PCA1)

The first two are MCF6 and PCL17; the last is RWB's full mean
reaction identity, still valid for the accepted source.

For z<=M/3, PCL's pair lower bound and the gate support imply

    T_acc(T,z)>0
       only if z<=C[1+E_initial(T)/P].               (PCA2)

Structural changes of constants cover the fixed initial z strip.
Thus, for each T,

    int_(z_0(T))^(M/3) z T_acc(T,z)dz
       <=C P int_(z_0(T))^(C[1+E_initial(T)/P]) 1 dz
       <=C[P+E_initial(T)].                          (PCA3)

Integrating over the fixed horizon interval gives the uniform
weighted accepted-reaction budget

    int_J int_(z_0(T))^(M/3) z T_acc(T,z)dz dT<=C.     (PCA4)

Because beta=4/(m_tau tau), the corresponding weighted physical
birth intensity also obeys

    int_J int_{z(t)<=M/3} z beta T_acc dt dT<=C.        (PCA5)

Every constant is independent of the native fine-prefix length M.
This statement concerns the ACCEPTED reaction only. It gives no
upper bound on int z T_rej dz, and one cannot replace T_acc by
T_chi in PCA4.

PCA is useful for distinguishing two facts. MCF's complete fine
budget is preserved by exact mean-cost cancellation. PCL forces
that cancellation rule to reject raw-balanced pairs over the
central long prefix on most horizons. PCA quantifies the amount
of weighted accepted source work which survives. It does not
provide the full reaction-canceling current required by the
original critical-clock argument.

Exact dependencies: MCF `6089f1d8d659daccad4dc4132495015b6910bfac`;
PCL `220cbeaefadbd7f3d512ba72298355b5877ae06d`;
RWB `f1dcea6c868fc8876b22889db10fe117d922fe9a`.
The short integration argument was reconstructed here after
/root/covariance_gate sent the same corollary. Its scope follows
directly from the audited dependency statements.
