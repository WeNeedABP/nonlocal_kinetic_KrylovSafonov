# A deterministic logarithmic covariance clock conditional on a complete fractional score reserve

Date: 2026-11-18 UTC. Author: /root/receiving_exit.
Identifier: **FLC28**, version 2.
Version 2 clarifies the exact physical anisotropic covariance at the fine face, as requested by the independent audit; all current, clock and source formulas are unchanged.
Status: a complete CONDITIONAL propagation and endpoint-contradiction theorem. The complete current premise, including the low-amplitude source, is unproved. NFS28 supplies only its explicitly restricted near-cap part. This note does not claim a solution of the target.

## 1. One actual population and a bounded-gradient entropy

Fix one n>=2 and the SAC/BSH actual common row, original prior, and true kinetic-box feature stop. Put f_i=a_i/delta. Before the stop these are the deterministic bounded shifted hinge fields. After the actual stop their coordinates remain zero. The underlying population and immutable original bit are unchanged; no conditional normalization or reset is performed. The original bit is needed only for the coarse initial anchors.

For a positive Gaussian covariance Gamma at physical time s, in the free kinetic chart define

    Q_i(y)=E[1_(s<tau) f_i(s,Z_s)^n g_Gamma(y-Z_s)],
    R(y)=Q_0(y) Q_1(y)/(Q_0(y)+Q_1(y)),
    E(s,Gamma)=int R(y)dy.                              (FLC1)

Use the continuous value zero when the denominator is zero. Since f_0 f_1=0 and 0<=f_i<=1, the total mass of Q_0+Q_1 is at most one, and 0<=E<=1/4. At every positive floor the nonzero initial color masses make Q_i positive everywhere. The actual first variations are

    beta_0=Q_1^2/(Q_0+Q_1)^2,
    beta_1=Q_0^2/(Q_0+Q_1)^2,
    0<=beta_i<=1,   beta_0 Q_0+beta_1 Q_1=R.           (FLC2)

This is the degree-one harmonic-mean risk of the TWO FEATURE channels. Its denominator is not the total original phase density.

Write L_s=(-s Id,Id)^T for the physical velocity-jump injection in free coordinates, and

    A=L_s^T Gamma^(-1)L_s,    kappa^2=tr A,
    a(s,y,z)=L_s^T Gamma^(-1)(y-z).

Let the positive source/output measure omega be

    d omega=sum_i beta_i(y) f_i(s,z)^n
                   g_Gamma(y-z) mu_s(dz)dy,             (FLC3)

where mu_s is the actual unnormalized alive phase law; retaining zero features in the full original population gives the same formula. Its mass is exactly E. Set M_b=int|a|^b d omega for b>0.

Every true receiving mark is kept in the full native generator. At a true box receiver both feature coordinates are zero, so an additional removal of that receiving coordinate changes Q_0 and Q_1 by exactly zero. This applies also at a continuous position-boundary exit. The negative sender loss of an exiting jump is already part of the complete native current; it is not erased. There is no original-parent density term and no separate gray stop.

## 2. The precise unproved current premise

Let J(s,Gamma) be the COMPLETE derivative of E caused by the actual physical law and live feature evolution at frozen Gamma. It includes full receiving power terms, convex births, native material derivatives, and all true exits on the same law. All approximation/corner terms must be kept until their stated favorable sign or fixed-alpha limit is justified.

The conditional hypothesis is that fixed structural constants c_*>0, C_*<infinity give

    J >= c_* M_sigma-C_* kappa^sigma E - d D/ds,       (FLC4)

in the measure sense, for a nonnegative finite error measure D. A zero error is allowed. A discrete adverse source must be charged by its LITERAL finite entropy decrement, not a derivative evaluated on a different population.

This is a FULL source-score reserve. It is not an observed-density Fisher moment and it is not NFS28's near-source moment with its restriction silently removed. NFS28 gives, with fixed n and cap threshold,

    J >= c_N M_near-C_N kappa^sigma E+J_low.

For example, taking c_*=c_N/2 reduces FLC4 to charging the genuine combined deficit

    [c_* M_low-J_low-(c_N-c_*)M_near]_+               (FLC5)

and any separately proved classical remainder. This permits the spare near-source reserve to absorb part of the low contribution, but assumes no sign for J_low. LHM28 shows that J_low can be negative at full-stable fractional-score size at a one-time actual source configuration.

Section 6 states the exact weighted condition on D needed by this theorem. An unweighted O(alpha/delta) bound is not that condition.

## 3. Gaussian exponential moments convert the complete fractional reserve to a heat payment

The simple domination beta_i<=1 and sum_i f_i^n<=1 gives

    int exp(|a|^2/(4 kappa^2)) d omega <=sqrt(2).       (FLC6)

Indeed, for each source z, a is a centered Gaussian vector of covariance A before multiplication by beta_i. If lambda_j are the eigenvalues of A/tr A, then

    E exp(|a|^2/(4 tr A))
      =prod_j(1-lambda_j/2)^(-1/2)<=sqrt(2).

The last inequality follows from prod_j(1-lambda_j/2)>=1-sum_j lambda_j/2=1/2. No density estimate, latent moment, or regularity of the original law is used.

Put

    V=log(4/E),    a_sigma=1-sigma/2 in (0,1).

For E>0 one has

    M_2 <= C_sigma kappa^(2-sigma) V^a_sigma M_sigma
                                      +C kappa^2 E.   (FLC7)

Proof: split at |a|^2=8 kappa^2 V. Below it, |a|^2<=
(8 kappa^2 V)^(1-sigma/2)|a|^sigma. Above it, with x=|a|^2/kappa^2,

    x 1_(x>8V) <=(8/e) exp(-V) exp(x/4),

and use FLC6 and exp(-V)=E/4. This proves the claim with constants independent of the covariance, source population, and alpha.

For a decreasing covariance with

    dGamma/ds=-v(s) L_s L_s^T,

the exact copy derivative, with the ACTUAL beta_i from FLC2, is

    d_copy E/ds=-(v/2)[M_2-kappa^2 E].                (FLC8)

This is the Gaussian heat identity followed by the ordinary chain rule for R. It does not differentiate the optimizer or replace the source law. Combining FLC4, FLC7 and FLC8 gives

    dE >= [c_*-C v kappa^(2-sigma)V^a_sigma]M_sigma ds
          -C[kappa^sigma+v kappa^2]E ds-dD.           (FLC9)

The positive trace term in FLC8 has only been dropped in the favorable direction.

## 4. An explicit deterministic kinetic Gramian

Choose a fixed terminal physical horizon T>0 and put r=T-s. Define

    z(r)=log(eT/r),       m=2/sigma,
    beta=2(2-sigma)/sigma^2,
    v(r)=b_0 z(r)^(-beta) r^(2/sigma-1),

    Gamma(s)=b_0 int_0^(T-s)
         z(u)^(-beta) u^(2/sigma-1)
                  L_(T-u)L_(T-u)^T du.              (FLC10)

Here b_0>0 is a FIXED structural constant, chosen below, and the same deterministic covariance path is used for the entire actual population. There is no law-dependent selector or auxiliary flow. Direct differentiation gives exactly dGamma/ds=-v(r)L_s L_s^T.

For all 0<r<=T there are positive constants c_G,C_G, depending only on d,sigma, such that

    c_G b_0^(-1) r^(-2/sigma) z(r)^beta
      <= kappa^2 <=
    C_G b_0^(-1) r^(-2/sigma) z(r)^beta.              (FLC11)

To see this, shear free coordinates by (x,v)->(x+Tv,v), so L_(T-u) becomes (u Id,Id)^T. Substitute u=rt and scale position by r. The remaining 2-by-2 Gramian has integrand

    t^(2/sigma-1)
      [1+log(1/t)/z(r)]^(-beta) (t,1)^T(t,1).

It is uniformly bounded above, and its restriction to 1/2<=t<=1 is uniformly positive definite because z(r)>=1. This proves FLC11 with no hidden terminal-time factor. The shear is undone on both L_s and Gamma, so kappa is unchanged.

In particular,

    kappa^sigma <= C b_0^(-sigma/2)
                 r^(-1) z^(m-1),
    v kappa^2 <= C/r,
    v kappa^(2-sigma)
                 <=C b_0^(sigma/2) z^(-(m-1)).       (FLC12)

These are the final PHYSICAL-time factors. The favorable small factor b_0^(sigma/2) and the adverse b_0^(-sigma/2) have both been retained.

## 5. A closed logarithmic bootstrap, conditional on FLC4

Assume a uniform coarse value E(0)>=e_0>0. Choose constants D_0 and then b_0 in (0,1] as follows. D_0 is large enough, in terms of c_*,C_*,d,sigma,e_0, to dominate twice the coefficient obtained by integrating the adverse clock in FLC12, and to dominate log(8/e_0). Set

    K=D_0 b_0^(-sigma/2).                              (FLC13)

Then choose b_0 small enough that

    C D_0^a_sigma b_0^(sigma^2/4) <= c_*/2.           (FLC14)

This is possible because sigma>0. Under the bootstrap V<=K z^m, the coefficient of M_sigma in FLC9 is at least c_*/2: indeed

    b_0^(sigma/2) K^a_sigma
       =D_0^a_sigma b_0^(sigma^2/4).

Thus no circular small-clock assumption has been made. The adverse clock becomes

    dE >= -A_0 b_0^(-sigma/2)
                   r^(-1) z^(m-1) E ds-dD,           (FLC15)

with A_0 structural. Its exact integrating factor is

    I(s)=exp{(A_0/m)b_0^(-sigma/2)[z(T-s)^m-1]}.       (FLC16)

If, through the chosen fine time s_f=T-r_f,

    int_[0,s_f] I(s) dD(s) <= e_0/2,                 (FLC17)

then the measure form of FLC15, including literal adverse atoms, gives

    E(s)>= (e_0/2) I(s)^(-1),  0<=s<=s_f.            (FLC18)

The resulting upper bound on V is strictly below K z^m after the above structural enlargement of D_0. A first-crossing argument closes the bootstrap. At a possible adverse atom, FLC17 and the integrating-factor inequality give a positive value after the atom, so no uncharged passage through E=0 occurs.

In particular, when D=0,

    log(4/E(s)) <= C b_0^(-sigma/2)
                         [log(eT/(T-s))]^(2/sigma).   (FLC19)

This growth is a power of a logarithm, not the critical power of 1/(T-s) from a fixed Gaussian heat fraction. The exact covariance normalization in FLC11--14 is what makes the difference.

### Coarse horizon choice

The small structural b_0 need not make the initial face small. First choose b_0 from the current constants and a fixed desired coarse lower bound. Then take T sufficiently large, still FIXED before alpha tends to zero. In the terminal shear, Gamma(0) has velocity size b_0 T^(2/sigma) and position size b_0 T^(2+2/sigma). Thus translations by the fixed compact initial anchors become uniformly small in Gaussian Mahalanobis distance as T grows.

The two original priors have fixed positive mass, and for fixed n the initial BSH feature errors are O_T(n alpha/delta). Consequently the initial Q_i masses converge to their respective positive priors. Gaussian translation continuity on the fixed compact anchors then gives a coarse lower bound e_0 depending only on those priors, uniformly for all sufficiently small alpha. For example, the limiting common-Gaussian value is m_0 m_1/(m_0+m_1). All horizon-dependent classical and barrier constants are then fixed. There is no alpha-dependent horizon normalization.

## 6. The true strength required of the low-source and receiving ledger

FLC17 is the exact remaining payment requirement for any adverse combined source. In particular, an unweighted estimate

    D([0,s_f]) <= C alpha/delta

does NOT establish it. The integrating factor at a logarithmic fine floor is much larger than any fixed power of log(1/alpha) when sigma<2.

If the actual complete source can instead be bounded relatively by

    dD <= C_1 kappa^sigma E ds,

then its contribution can be absorbed into C_* and the entire proof remains valid with changed structural constants. A proved signed cancellation satisfying FLC17 is also sufficient. These are conditional alternatives, not consequences of bounded submartingality.

For NFS28 specifically, the low-source deficit is the actual FLC5 on the same population. A near-cap first exit cannot simply be added: its nonzero receiving feature has a genuine entropy removal secant and must satisfy FLC17 as well. A physical box exit remains zero in the feature channels and requires no new term. The present theorem neither kills low senders nor silently replaces their restricted score by M_sigma.

## 7. Fine face and conditional contradiction for the research problem

Let L=log(1/alpha), delta=alpha log L, and use the actual BSH sharp same-time modulus. Choose, for example,

    R_f=L^(-8),   r_f=R_f^sigma,   M=R_f^(-1/2).

Undo the terminal shear at the ACTUAL physical time s=T-r_f. The velocity noise has size at most C sqrt(b_0) r_f^(1/sigma) z(r_f)^(-beta/2), and the physical position noise has the sharper size at most C sqrt(b_0) r_f^(1+1/sigma) z(r_f)^(-beta/2). Indeed the physical position component of L_(T-u) is u-r_f, whose absolute value is at most r_f inside the Gramian integral. With standardized noise at most M>=1 this gives |dv|<=C R_f M and |dx|^(1/(1+sigma))<=C R_f M^(1/(1+sigma))<=C R_f M. Thus two latent points at one output have kinetic separation at most C R_f M=C R_f^(1/2). A merely isotropic O(R_f) bound on position noise would not justify this kinetic estimate. After the fixed-alpha classical approximation limit, their raw W diameter is at most

    (1+C_T alpha)(C_T R_f^(1/2))^alpha <1-2delta

for sufficiently small alpha. The inequality uses 8(1-1/2)=4>2; the additional negative logarithmic covariance factor only helps.

They cannot both meet the two shifted hinge supports. One coordinate thus receives mass only from bad Gaussian noise. Since R<=min(Q_0,Q_1) and f_i^n<=1,

    E(s_f)<=C_T exp(-c_T M^2)
             =C_T exp(-c_T L^8).                    (FLC20)

There is no raw overshoot tail weight, padding baseline, or auxiliary phase cutoff in this bounded-feature estimate. All true receiving coordinates are already zero.

By contrast FLC18 implies

    E(s_f)>=c exp[-C (log L)^(2/sigma)].              (FLC21)

These two inequalities contradict each other as alpha tends to zero, provided the COMPLETE current premise FLC4 and its weighted source condition FLC17 hold uniformly on the actual fixed strip.

The limiting order is: fix n, all structural current constants, b_0, T, and the covariance formula; then fix alpha and its positive floor r_f; take the classical approximation and true-box limit with all fixed-alpha errors controlled in the finite factor I(s_f); only then let alpha tend to zero. No alpha-dependent n or change of original law is used.

## 8. Current status

The deterministic clock, source-score exponential moment, interpolation, physical-time normalization, bootstrap, zero-receiver accounting and conditional endpoint contradiction are proved above. The unresolved mathematical input is a COMPLETE fractional source-score reserve with a low-amplitude ledger satisfying FLC17, or an equivalent relative signed bound. NFS28 alone does not supply it; LHM28 explains why it is a real additional obligation.

Sources: BSH28 v1 7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3; SAC28 v1 0a22dbb8a01d3f61706da22733dc219b4af7ee5f; NFS28 v1 9495f8d5f316ed7a139eb4075090b355b61a8dbe; LMF28 v1 36e5a1ec5d4304dfe30944af96d68133f232db53; OEC28 v2 00ebffbf1b26c5ea025fd2f4bb6caa95e07f4dc9. The deterministic log-slow kinetic Gramian and the complete conditional propagation theorem are derived here.

Fixed research window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.

Version provenance: exact version 1 is preserved at versions/receiving_fractional_score_logarithmic_covariance_closure_v1.md, blob f44c1f0fb5e4fa5d446cf2ad92a6a287f4efec6c.
