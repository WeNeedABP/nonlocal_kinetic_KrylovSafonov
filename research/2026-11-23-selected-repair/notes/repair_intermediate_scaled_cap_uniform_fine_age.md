# Scaling the variance cap with the intermediate power

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **IPS37**.
Status: proved observer scaling and native endpoint improvement;
conditional complete-current criterion. No shared-receiver/copy
comparison or unrestricted regularity theorem is asserted.

## 1. Exact scope and sources

This is a continuation of IPC37,
`repair_intermediate_power_native_cross_floor_and_small_clock_criterion.md`,
exact `ff35328607ae43c0376ae683ae6e15cd910d6eae`, whose fixed-cap
statement remains unchanged. Use its actual priors and fields and
the exact IPJ37 actual-law interface
`dbab1a19e0c740898338632ca84c38be0a37c33e`. The underlying sources,
read in full with their matching audits recorded in IPC, are IPF35
`70e26e371c0f9e102cdb6995ff78046a0bc8a26f`, CFC35
`9b4d41fb047eb8281481c3d0de39505b6f4ad87a`, NCF35
`6e9d78fadc0ca0422e358a267e57f2a5f27a593c`, and JEM35
`c5d03e8118dcee2dbfcb4ab87d0aea1b8eecc1b1`.

Fix sigma in (0,2), beta=sigma/2, a native horizon T, and

    r>1, a_0=c-r>=1, c>=2, 0<p<=p_0<=1/4,
    k=r+a_0/p,           r(1-p)+kp=c.                       (S1)

The pooled actual mass is one. The caps u_i=1-f_i/H are disjoint
and the own-height ledger gives sup_t int D dmu_t<=M_D, where
D=min(f_0,f_1). All constants below may depend on the fixed
r,c,sigma,T and observer parameters. They do not depend on
p,H, the native classical stage, or a sufficiently small fixed
terminal-chart covariance floor. There is no claim of uniformity
as c-r tends to infinity.

## 2. Exact scaled-cap law and literal boundary copy

Fix c_*>0 and A>0. The observer Poisson measure has intensity

    c_* p^beta C_beta ds a^(-1-beta)da,

and its variance contribution at absolute future time s is

    b_(T,p)(s,a)=min(a,A p (T-s)^(1/beta)).                  (S2)

In fixed terminal free coordinates, with L_s=((T-s)I,I)^T, set

    Gamma_p(t)=int_(t,T) b_(T,p)(s,a)L_s L_s^T N_p(ds,da).

Under the mark substitution a=p b the Poisson intensity becomes
the fixed intensity c_* C_beta ds b^(-1-beta)db. Coupling all p
to this one measure N_* therefore gives the exact pathwise identity

    Gamma_p(t)=p Gamma_*(t),
    Gamma_*(t)=int_(t,T)min(b,A(T-s)^(1/beta))
                                      L_sL_s^T N_*(ds,db). (S3)

Thus Gamma_* is exactly CFC's fixed capped observer. No uncapped
stable covariance or p-dependent positive-moment estimate is needed.

The p in S2 is a fixed parameter of this objective. The cap depends
on the mark's own absolute time s and T, and not on the current
lower endpoint t. Its derivative is consequently the literal removal
of the boundary marks. For a fixed actual prior, the covariance
generator is exactly

    c_*p^beta int [F(Gamma+min(a,Ap tau^(1/beta))L_tL_t^T)
                                      -F(Gamma)] m_1(da), (S4)

where tau=T-t and m_1 includes the stable normalization. There is
no derivative of the retained future contributions and no additional
copy term from S3. Formula S3 is a law/coupling identity, not a rule
to resize the marks while differentiating t.

Adding epsilon I in this same fixed chart adds no boundary copy.
Write Gamma_(p,epsilon)=p[Gamma_*+(epsilon/p)I]. The actual
IPJ finite-floor law is therefore available for every fixed p,H,
epsilon>0, and positive fine age. No raw optimality in a limiting
singular observer is inferred.

## 3. Inverse clock and coarse face

For kappa_t(Gamma)=||Gamma^(-1/2)L_t||, S3 and CFC imply

    E kappa_t(Gamma_(p,epsilon))^sigma
       <=p^(-beta) E kappa_t(Gamma_*)^sigma
       <=C/(p^beta tau).                                   (S5)

The same scaling holds for every inverse-clock moment, with the
appropriate power of p. Normalized positive covariance moments of
Gamma_* are all finite by the capped Poisson construction.

At t=0, Gamma_*(0)>0 almost surely and is finite. Hence fixed
m_*,M_*,rho_*>0 give

    P{m_* I<=Gamma_*(0)<=M_* I}>=rho_*.                      (S6)

If epsilon<=p, the normalized covariance Gamma_(p,epsilon)(0)/p
lies between m_* I and (M_*+1)I on the same event. IPC's exact
two-atom Gaussian computation then gives a coarse lower gap

    Zbar(0)>=z_*>0,                                        (S7)

uniformly for all sufficiently small p. The classical native stage
is chosen after H,p,epsilon so that its actual own births approach
the saturated two-atom entrance, including k f_i(0)/H tending to
zero. This is a strict finite-parameter statement on the actual law.

## 4. Rescaled own noise removes the fine-face p loss

Retain IPC's ordered opposite-color measure

    R_ij=a_i^p b_j^(1-p),
    Pi_ij=R_ij(y)dy Q_i(dz_i|y)Q_j(dz_j|y),
    a_i=K(u_i^k mu), b_j=K(u_j^r mu),
    h_i=k log(1/u_i), h_j=r log(1/u_j).

For the ACTUAL Gamma_(p,epsilon), let xi_i be each source's own
whitened Gaussian noise and set eta_i=sqrt(p)xi_i. IPC C5 gives

    int exp[p h_i+(1-p)h_j+theta(|eta_i|^2+|eta_j|^2)]
                                   dPi_ij <=C_theta,        (S8)

because (1-p)|xi_j|^2>=p|xi_j|^2. The constant is uniform in p.

The physical noise equals

    Gamma_(p,epsilon)^(1/2)xi_i
            =[Gamma_*+(epsilon/p)I]^(1/2)eta_i.             (S9)

NCF's physical/free-coordinate noise conversion can therefore be
applied to eta_i using the normalized covariance Gamma_*+(epsilon/p)I.
For rho=tau^(1/sigma) and all tau>=tau_f, the sufficient floor
condition is

    epsilon<=c_T p tau_f^(2(1+sigma)/sigma).                 (S10)

It implies a common random C_1 with fixed positive moments such that

    d_0(z_i,z_j)<=C_1 rho(1+sqrt(S_eta)),
    S_eta=|eta_i|^2+|eta_j|^2.                              (S11)

The factor sqrt(p) has canceled BEFORE the spatial snowflake is
taken; this is why the position component introduces no residual
power of p. The constant C_1 depends on the actual normalized
covariance and includes its cross terms. No independent noise or
posterior replacement has been made.

As in IPC, put m_p=min(kp,r(1-p)) and
q=m_p c_phi/(2H log 2). The native cap-pair inequality yields

    p h_i+(1-p)h_j>=q log(1/d_0)-C/H.

The scalar minimization now uses theta S_eta, not theta p S_eta:

    theta S_eta-q log(1+sqrt(S_eta))
          >=-(q/2)log[2(1+q/(2theta))].                     (S12)

Inserting S11--S12 into S8 and averaging the actual covariance
proves

    int E R_ij<=C exp(C/H) tau^(q_*/(sigma H)),              (S13)

for H sufficiently large, with q_*>0 uniform in p. To average
C_1^q, use one fixed positive covariance moment and concavity:
E C_1^q<=exp(Cq) when q is below that moment. The other scalar
factor in S12 is also exp(O(q)) uniformly for q<=q_0.

The exact within-color term remains bounded by a_0 M_D/H.
Consequently

    Zbar(T-tau)<=a_0 M_D/H+C exp(C/H)
                                      tau^(q_*/(sigma H)). (S14)

Choose B=a_0 M_D+1. There is a positive fine age tau_f, independent
of p, satisfying

    Zbar(T-tau_f)<=B/H,
    log(T/tau_f)<=C H log(CH).                             (S15)

Here tau_f is chosen after H and the fixed r,c. Then choose p,
epsilon obeying S10, and the classical stage in that order. The
fine estimate is uniform in all later choices. In particular no
log(1/p) term remains in S15. The exponent m_p is bounded by
r(1-p); increasing c-r alone does not increase this particular
fine exponent beyond the fixed base-power scale r.

## 5. Improved conditional closing criterion

Assume as an EXTRA full-current premise on the actual finite-floor
law, while Zbar>B/H, that

    dZbar>=-[gamma(p)/tau]dt-dnu_H,
    nu_H([0,T])<=C_*/H+epsilon_stage,                       (S16)

where gamma(p) tends to zero and C_* is independent of p,H,
epsilon and the native stage. Every actual receiving tail, source,
shared-field term and literal boundary copy must be included in
this premise. No frozen positive reserve may be spent through an
undefined infinity-minus-infinity expression.

The first crossing of B/H occurs by T-tau_f. S7, S15 and S16
give

    z_*-B/H<=C gamma(p) H log(CH)+C_*/H+epsilon_stage.        (S17)

First choose H large. Then choose p sufficiently small, choose
epsilon by S10, and finally the stage. The right side is strictly
smaller than the left side, a contradiction at positive age.
Thus gamma(p)->0 is sufficient; the extra condition
gamma(p)log(1/p)->0 in the earlier fixed-cap presentation is
unnecessary for this scaled-cap observer.

In particular a complete bound -Cp E[kappa^sigma N_K], with
N_K<=2, gives gamma(p)=C p^(1-beta) by S5 and would close.
The passive IPG leading-current estimate establishes only one
component of that premise. The shared receiving/copy comparison
is still an open requirement.

## 6. Scope

The new unconditional conclusions are the exact scaled-cap law,
the uniform-in-p native fine age, and the corresponding conditional
criterion. Changing p with time would introduce the explicit
parameter derivative of the IPF objective and a different fixed
future-mark law. Neither that modification nor any cancellation
using its relative-entropy derivative is asserted here.
