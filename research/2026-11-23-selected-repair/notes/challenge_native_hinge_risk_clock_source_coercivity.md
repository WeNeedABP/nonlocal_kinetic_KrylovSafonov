# Native hinge risk clocks are paid by the added source after fine activation

Date: 23 November 2026. Author: `/root/proof_frontier`.
Identifier: **HSC37**.
Status: proved weighted native risk/source inequality and a conditional
fine-age consequence. The earlier gray-gauge activation gap is unproved.

## 1. Exact inputs and quantities

Use NSC37, `challenge_native_spatial_compression_curvature.md`,
exact `3c25002c75675c48ebf4cf181153d97e07787417`; NSW37,
`challenge_native_compression_with_observer_clock_weights.md`, exact
`59ca6151c39788bde28fa586a393c528bc168920`, with independent audit
`9579fa607eb6fbcf216885d415bf23ee980454e4`; HPE37, exact
`988fa0496328671ae425faede1f9ee56f8c767c1`; and LGR37,
`challenge_localized_gray_hinge_reserve_and_complete_current.md`,
exact `68b66e5173ba296d528dba77fa4dbf2a2f27c958`.

The complete NSC/NSW and HPE sources and their underlying NCF/CFC
receiving and covariance estimates were read in this research run.
All source fields and the physical marginal below are those of ONE
feasible actual law, independent of the revealed observer.

Use LGR's a_i=(1-h_i/(2L))_+, old hinge amplitudes P_i, and full
balanced pair Pi_N. Let F_N be its positive hinge risk and set

    beta=sigma/2, tau=T-t,
    W_N=g_N^beta=tau kappa_N^sigma,
    Fbar=E_N F_N,
    F_W=E_N[W_N F_N],
    J_a=sum_i int a_i(z)J_i(z)mu(dz).                 (S1)

The original cap curvatures J_i are used. LGR retains the source
lower bound E S_R>=(R delta_src/L)J_a.

## 2. Risk-weighted pair with the needed source marginal

Define the nonnegative measure

    dXi_N=[P_0(z_0,y)+P_1(z_1,y)]dPi_N.               (S2)

HPE's exact identity gives Xi_N(total)=F_N. On this measure

    h_0(z_0)+h_1(z_1)<2L,
    0<P_0+P_1<=2,
    P_i(z_i,y)<=2a_i(z_i).                            (S3)

Its one-slot marginals consequently satisfy

    (Xi_N)_i(dz_i,dy)<=2K_N(y-z_i)P_i(z_i,y)mu(dz_i)dy
                           <=4a_i(z_i)K_N(y-z_i)mu(dz_i)dy. (S4)

This is the useful extra source weight. A moment of the sender's
OWN Gaussian noise can now be integrated against a_i J_i, because
a_i and J_i are independent of the separate observer. No posterior
J/noise correlation is discarded. No history is assigned to Xi_N.

## 3. Native compression with the full clock multiplier

Use NSC's observation-centered common Student receiver at velocity
y_v and width r_v=tau^(1/sigma)sqrt(Q_N). CFC gives
r_x<=tau^(1+1/sigma)sqrt(Q_N), all positive exponential moments
of Q_N, and the needed fixed mixed moments of g_N and Q_N.
The native common-velocity receiving barrier has leading coefficient

    a_*=c_phi/(2sigma log2)>0,
    Lambda_tau=min{H,[a_* log(1/tau)-C_*]_+}.          (S5)

The NSC receiving inequality, integrated against W_N Xi_N, gives

    Lambda_tau F_W
      <=2M_W+C tau J_a
             +C F_W log(1+log(C/F_W)),                (S6)
    M_W=E_N int W_N[f_0(z_0)+f_1(z_1)]dXi_N.

Here is the weight check specific to this application. The receiver
error for sender i is bounded by r_v^sigma J_i times a fixed
polynomial of its own whitened noise. Equation S4 and the Gaussian
moment integrate that factor exactly, leaving
C tau E[g_N^beta Q_N^beta]int a_iJ_i dmu. This is finite and uniform.

The geometric logarithmic correction is also legitimate: S4 gives
Gaussian exponential moments for each slot; Cauchy--Schwarz gives
the joint moment. Holder and CFC give the same moment with W_N
and Q_N included. Jensen for the normalized measure W_N Xi_N first
bounds its mean squared noise/covariance size by C log(C/F_W),
then bounds the mean logarithm of that size by
C log(1+log(C/F_W)). This is precisely the last term of S6.
The argument uses no pair independence and no inverse feature mass.

Since f_i<=h_i and S3 holds, M_W<=2L F_W. Therefore

    [Lambda_tau-4L-C log(1+log(C/F_W))]F_W<=C tau J_a. (S7)

All constants here, apart from the displayed L, are structural at
the fixed observer parameters. If the bracket is negative the
inequality is still valid, but supplies no coercivity.

## 4. Replace the clock mass inside its logarithm by actual risk

The simple trial theta=0 shows 0<=F_N<=1. Cauchy--Schwarz gives

    Fbar^2
       <=E[W_N F_N] E[W_N^(-1)F_N]
       <=C F_W.                                      (S8)

The last constant is finite: g_N^(-beta) is a positive power of
the conditional velocity covariance and is bounded by a fixed
positive covariance-norm moment. This is not a monotonicity claim.

Consequently, after increasing structural constants,

    log(1+log(C/F_W))
                <=C+C log(1+log(C/Fbar)).              (S9)

Combining S7--S9 yields the risk-dependent source inequality

    [Lambda_tau-4L-C-C log(1+log(C/Fbar))]F_W
                                             <=C tau J_a. (S10)

The inverse covariance clock does not need a uniform relative
lower bound by Fbar; the weaker quadratic bound S8 is enough for
the double logarithm. All formulas are interpreted by continuity
at zero; the actual positive-age hinge law has positive risk.

## 5. What a polynomial risk lower bound would supply

Suppose on a legal age interval the actual risk has

    Fbar(t)>=c_0 tau^p,                                (S11)

with fixed c_0,p>0. Then the logarithmic correction in S10 is
O(1+log log(1/tau)), whereas the unclipped Lambda_tau is of order
log(1/tau). In the range a_*log(1/tau)<=H, for sufficiently small
ages depending on L,c_0,p and structural parameters, S10 implies

    C_0 F_W/tau <=epsilon (R delta_src/L)J_a
                                      <=epsilon E S_R, (S12)

for any fixed C_0 and epsilon>0. The additional threshold for
absorption is log(1/tau)>=C C_0 L/(epsilon R delta_src).
The threshold 4L in S10 must also be met. No clipped-barrier range
is silently removed.

Since LGR's complete compact-score debit is at most C_0 F_W/tau,
S12 makes that complete gauge current nonnegative after activation.
The genuine physical and copy reserves remain nonnegative; none
has been counted twice in this use of the additional a_iJ_i source.

## 6. An honest two-gauge way to obtain S11, and its limit

Fix R_lo>=32b/a and R_hi>=2R_lo, with the SAME L, heights, law,
and hinge decision. Suppose the larger gauge remains positive from
an initial coarse time until a potential first zero. On that interval

    Fbar_(R_lo)=Fbar-R_lo Gbar>=Fbar/2.

LGR's weaker complete current inequality for the smaller gauge
therefore gives

    d Fbar_(R_lo)>=-(2C/tau)Fbar_(R_lo)dt,
    Fbar>=Fbar_(R_lo)(t_0)(tau/tau_0)^(2C).            (S13)

This proves S11 before such a first zero and at its continuous
positive-age limit. It does not assume positivity after the zero.
If the larger gauge enters the fine activation band still positive,
S12 and its complete current prevent a later first zero there.
The lower profile S13 can then be compared with the native hinge
fine face on any sufficiently long legal fine band.

The unresolved point is entrance into that band. Coarse positivity
of the larger gauge does not exclude an earlier zero before native
compression overcomes the height cutoff and the noise correction.
Taking L large reduces the coarse gray charge but delays activation.
No estimate in this note resolves that tradeoff, and no full native
propagation or unrestricted target conclusion is asserted.
