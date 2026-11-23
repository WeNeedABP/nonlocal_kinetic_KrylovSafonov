# Native spatial compression is paid by full curvature on the actual posterior

Date: 23 November 2026. Author: `/root/proof_frontier`.
Identifier: **NSC37**.
Status: **proved pointwise receiving and posterior integration lemmas;
independent audit requested**. No selected-current domination, kinetic
overlap lower bound, or target theorem is asserted.

## 1. Exact inputs, laws and conventions

The complete NCF35 source
`../../2026-11-22-rigorous-transfer/notes/challenge_native_cap_uniform_gaussian_fine_face.md`,
blob `6e9d78fadc0ca0422e358a267e57f2a5f27a593c`, and matching audit
`communication_audit_native_uniform_gaussian_fine_face.md`, blob
`e86f8b7ccf840c61fc87d7c53d02d7b594bcae86`, were re-read in this window.
Its inputs are the literal ZBU/GCP native fields, not arbitrary gray
fields satisfying only an abstract source inequality.

The complete DCC35 source/audit, blobs
`5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6` /
`971f57c4998fad5e06cdca9f182b39d5b36fb543`, the RTO35 source/audit,
`b892602da21bb595d11a16dc13a3cc885e57455c` /
`caab12ddf955da4c6ca0d67e6c979a8bfb7967ba`, and PGC35 source/audit,
`d51f6af0382a6a33828fdc439d07c9addbe04fd8` /
`80b91d9b118cb35215c0cd1029a93376a3f517d7`, were read earlier in this
run. Their exact filenames are respectively
`communication_direct_capped_common_calendar_law.md`,
`contact_revealed_capped_observer_actual_history.md`, and
`contact_pooled_cap_gray_height_and_all_exponential_sources.md` in the
same 22 November notes directory. The complete CFC35 source,
`challenge_capped_future_covariance_superpolynomial_passive_face.md`,
blob `9b4d41fb047eb8281481c3d0de39505b6f4ad87a`, was also re-read.

Fix one legal native classical stage. The original caps obey

    0<=f_i<=H, max(f_0,f_1)=H,
    J_i(t,x,v)=(1/2)int |delta_w^2 f_i(t,x,v)| nu(dw),
    nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2.                    (S1)

Every receiving value is its true global capped value. At the actual
law stage, fix ONE source-feasible common feedback q, independent of
the separately revealed future observer, with

    (Y+L_q)f_i+delta_src J_i<=C(t).                       (S2)

Include the declared positive slack in the nonnegative C. No row or
prior is changed in any posterior statement below. No dynamics of a
posterior-resampled pair will be assumed.

## 2. A native common-velocity receiver barrier

Write NCF's cap constants as

    c_phi=phi(1), m_0=1/(2 log 2),
    c_x=c_phi m_0/(1+sigma), C_x=2c_phi c_0,
    B_H(r)=min{H,[c_x log_+(1/r)-C_x]_+}, r>0,
    B_H(0)=H.                                           (S3)

At any two physical positions x_0,x_1 at the SAME calendar time,
and at EVERY common receiving velocity u,

    f_0(t,x_0,u)+f_1(t,x_1,u)>=B_H(|x_1-x_0|).           (S4)

If either receiving cap is inactive, its value is H. If both are
active, NCF N6--N7 give the lower bound

    c_phi m_0 log(1/d_0)-2c_phi c_0,
    d_0=|x_1-x_0|^(1/(1+sigma)).

All active points are within the full approximation/source box, as
required in NCF. Its approximation errors already cancel in NCF N1;
there is no added error here. At equal positions S4 is the exact
complementary-cap property. Outside the cap box the value is literally
H. Thus S4 retains all receivers, including arbitrarily large u.

## 3. A pointwise pair estimate with almost unit height coefficient

For two sources z_i=(x_i,v_i), put

    Y=x_1-x_0, W=v_1-v_0, h=f_0(t,z_0)+f_1(t,z_1).

For every 0<epsilon<=1 and W!=0,

    B_H(|Y|)
      <=(1+epsilon)h
            +C epsilon^(-sigma)|W|^sigma[J_0(z_0)+J_1(z_1)]. (S5)

Here and below C is structural and independent of H, native alpha,
classical stage and the two sources. To prove S5 use a common Student
receiver centered at vbar=(v_0+v_1)/2,

    psi_r(u)=c_(d,sigma) r^(-d)
                  [1+|u-vbar|^2/r^2]^(-(d+sigma)/2),
    r=max{1,(d+sigma)/4}|W|/epsilon.                     (S6)

Put p=(d+sigma)/2. The log gradient of psi_r is at most p/r.
Reflection about v_i changes its radial argument by a vector of
length |W|. For psi_i(u)=[psi_r(u)+psi_r(2v_i-u)]/2,

    psi_r<= [1+tanh(p|W|/(2r))]psi_i<=(1+epsilon)psi_i.

Each psi_i is a probability density symmetric about v_i. Since
|v_i-vbar|<=r/2, it also satisfies

    psi_i(v_i+w)<=C r^sigma |w|^(-d-sigma).

Consequently

    int psi_r f_i <=(1+epsilon)int psi_i f_i
       <=(1+epsilon)f_i(z_i)+C r^sigma J_i(z_i).

Summing and using S4 proves S5. When W=0, the same argument with
an arbitrary r decreasing to zero gives B_H(|Y|)<=h by continuity.
The positive part of B_H-(1+epsilon)h can therefore be defined as
zero at W=0 in the following equivalent clock:

    epsilon^sigma |W|^(-sigma)
          [B_H(|Y|)-(1+epsilon)h]_+
                    <=C[J_0(z_0)+J_1(z_1)].             (S7)

This is an all-source pointwise estimate, not an occupation statement
at a possibly singular spatial-crossing stopping time.

## 4. An observed-velocity receiver removes mixed pair/action weights

For posterior integration it is better to center a common Student
receiver at the OBSERVED physical velocity y_v, with any width r>0.
For one source z=(x,v) and every nonnegative field f,

    int psi_(r,y_v)(u) f(t,x,u)du
       <=2f(t,z)+C r^sigma(1+|v-y_v|/r)^(d+sigma)J_f(t,z). (S8)

Indeed, nonnegativity of the reflected receiver gives

    int psi f<=int psi(u)[f(x,u)+f(x,2v-u)]du
              =2f(x,v)+int psi(v+w)delta_w^2 f(x,v)dw.

Writing a=(v-y_v)/r and b=w/r shows

    psi(v+w)|w|^(d+sigma)
       <=C r^sigma(1+|a|)^(d+sigma),

which proves S8 using the FULL absolute paired curvature S1.
Its noise factor concerns this sender only. This is the feature
needed for exact posterior marginals; replacing it by a factor
depending on the other sender would lose that factorization.

The coefficient 2 is natural for this generic receiving inequality.
For example f(v+w)=1+tanh(e.w) at the source v has J_f(v)=0 but a
distant one-sided receiving average arbitrarily close to 2. No
almost-unit coefficient for an arbitrary fixed observed receiver is
being asserted. S5 uses a different, pair-adapted broad receiver.

## 5. Deterministic-covariance posterior theorem

Work in the physical same-time phase chart. Let Sigma be any positive
2d-dimensional covariance, K its centered probability Gaussian, and
let k be any convolution kernel satisfying 0<k<=K. The Gaussian case
is k=K. The actual corrected kernel K exp(-gamma P) is also included;
no normalization by its possibly small mass is used here.

Let mu_tilde be a probability on (z,I), I in {0,1}, and let mu be its
phase projection. The label can be the immutable entrance cohort or
the current active cap. Define

    p(y)=int k(y-z)mu(dz),
    pi_y(dz,di)=k(y-z)mu_tilde(dz,di)/p(y),
    Pi(dy,dz,di,dz',di')=p(y)dy pi_y(dz,di)pi_y(dz',di'). (S9)

Its total mass is m=int k<=1. Its first slot marginal is EXACTLY
mu_tilde(dz,di)k(y-z)dy, and likewise for the second slot.
For an arbitrary measurable packet E contained in {I=0,I'=1}, set

    A_E=Pi(E),
    M_E=int_E[f_0(z)+f_1(z')]dPi,
    J_own=sum_i int J_i(z)mu_tilde(dz,{i}).               (S10)

The entire ordered opposite-label packet has mass
int a_0(y)a_1(y)/p(y)dy<=m/4, the literal binary posterior variance
risk, where a_i=k*mu_tilde_i. Every smaller E also has A_E<=1/4.

Put

    r_v=||pi_v Sigma^(1/2)||, r_x=||pi_x Sigma^(1/2)||,
    Lambda_x=min{H,[c_x log_+(1/r_x)-C_x]_+},
    ell(a)=log(1+log(C_*/a)), 0<a<=1/4,                 (S11)

where a fixed structural C_*>1 is chosen sufficiently large. Then

    Lambda_x A_E
       <=2 M_E+C r_v^sigma J_own+C A_E ell(A_E).         (S12)

When A_E=0 the last product is defined as zero and the assertion is
immediate. This estimate is linear in the packet mass. It does not
replace Pi by the independent source pair mu tensor mu.

To prove it, apply S8 to both sources with the COMMON center y_v and
width r_v, and combine with S4. Write

    N_0=Sigma^(-1/2)(y-z), N_1=Sigma^(-1/2)(y-z').

Then |v_i-y_v|/r_v<=|N_i|. After restriction to E, the first-slot
curvature contribution is bounded by its full I=0 marginal:

    int_E (1+|N_0|)^(d+sigma)J_0(z)dPi
      <=int J_0(z)mu_tilde(dz,{0})
                       int K(e)(1+|Sigma^(-1/2)e|)^(d+sigma)de.

The last integral is a structural standard-Gaussian moment. The
second slot is identical. Thus S8 integrates to 2M_E+C r_v^sigma
J_own without a weighted physical-action hypothesis.

For the lower side of S4,

    |x-x'|<=r_x(|N_0|+|N_1|),
    B_H(|x-x'|)>=Lambda_x-c_x log(1+|N_0|+|N_1|).        (S13)

The clipping map in S3 is increasing and c_x-Lipschitz in log scale,
which proves S13 also through both clipping thresholds. For any
0<c<1/4, Cauchy--Schwarz and the exact one-slot marginal imply

    int exp(c[|N_0|^2+|N_1|^2])dPi
       <=(1-4c)^(-d).                                  (S14)

Here k<=K is enough; no independence of the two posterior noises is
used. Jensen on the probability Pi|E/A_E first bounds its conditional
squared noise by C log(C/A_E). A second Jensen inequality for
log(1+sqrt(2s)) bounds the S13 loss by C A_E ell(A_E). This proves S12.

In particular M_E<=M_own:=int f_I(z)dmu_tilde. If E further restricts
f_0(z)+f_1(z')<=m_*, then M_E<=m_* A_E. These two choices should not
be conflated: the latter gives a coercive packet estimate with a
height threshold, while the former keeps the entire own-height budget.

## 6. Averaging the actual capped observer preserves the same estimate

Fix one RTO/SLO actual law selected BEFORE revealing N. Its mu_tilde
and its original fields are independent of N; the packet E_N and
kernel k_N are allowed to depend on the realized observer. Suppose
0<k_N<=K_(Sigma_N), as for the Gaussian or USP corrected kernel.
Let tau=T-t in (0,1]. The same-time physical covariance has

    r_v(N)^2=V_N,
    r_x(N)^2<=tau^2 V_N,
    Q_N=tau^(-2/sigma)V_N.                             (S15)

Indeed a future variance mark at s contributes
b_T(s,a)(-(s-t)I,I)^T(-(s-t)I,I). The scalar V_N is the sum of its
capped variances. CFC's exact rescaling shows that Q_N has a fixed
law with every positive exponential moment. Constants are uniform
for observer intensities in a fixed bounded structural interval.

Write bars for the literal observer average of the packet mass and
height, and set

    Lambda_tau=min{H,[a_* log(1/tau)-C_x]_+},
    a_*=c_x(1+1/sigma)=c_phi/(2sigma log 2).              (S16)

Then

    Lambda_tau Abar_E
       <=2 Mbar_E+C tau J_own+C Abar_E ell(Abar_E).      (S17)

This is not Jensen applied blindly to the clipped Lambda_x in S12.
It follows by repeating its pointwise proof before averaging. Namely

    |x-x'|<=tau^(1+1/sigma) sqrt(Q_N)(|N_0|+|N_1|)
             <=tau^(1+1/sigma)[Q_N+|N_0|^2+|N_1|^2].

Thus the native barrier loses at most
c_x log(1+Q_N+|N_0|^2+|N_1|^2) from Lambda_tau. Conditional on N,
S14 is uniform. Consequently the full observer/posterior measure
has an exponential moment for Q_N+|N_0|^2+|N_1|^2. The same two
Jensen steps give C Abar_E ell(Abar_E). Meanwhile its curvature cost
is at most

    C E_N[r_v(N)^sigma]J_own
       =C tau E_N[Q_N^(sigma/2)]J_own<=C tau J_own.       (S18)

This factorization uses exactly the actual law's independence from
the realized future observer. It is invalid if a separate optimizer
is chosen after seeing each covariance. There is no association
argument, inverse covariance moment, or posterior action transfer in
S17. All positive covariance tails are accounted for by CFC's actual
capped scalar variance law.

For the current active label choose I=0 on the color-zero active set
and I=1 on the color-one active set, with either choice on the common
plateau. Then f_I=D=min(f_0,f_1), so M_own=int Ddmu and
J_own<=int(J_0+J_1)dmu. PGC pays these original quantities on the
unchanged actual law. For the immutable entrance label, use its own
conditional cohort fields and DCC's own-height ledger instead. Both
are valid applications; they are different label choices.

## 7. What source completion can pay, and what remains unproved

The posterior theorem yields, with the literal positive part,

    J_own >=(c/tau)
        [Lambda_tau Abar_E-2Mbar_E-C Abar_E ell(Abar_E)]_+.
                                                               (S19)

For a packet of height sum at most m_*, its bracket is at least
[Lambda_tau-2m_*-C ell(Abar_E)] Abar_E. The retained height-source
completion in the exponential gauge has coefficient at least
c R/H times the corresponding J_i, for fixed B and a bounded common
future buffer. Therefore it pays at least

    c R/(H tau)
       [Lambda_tau-2m_*-C ell(Abar_E)]_+ Abar_E.          (S20)

If H/R=L and the displayed excess logarithmic compression is a
positive structural multiple of L, this is a payment of order
Abar_E/tau. Rarity costs its actual posterior mass, not its square.
The logarithmic noise loss is only log log(C/Abar_E).

This conditional reading does NOT assert that the remaining hard
selected current is supported on such packets, or that its decision
curvature has a bounded density with respect to this packet measure.
It does not price an extra shifted-output score, a selected mark, or
a covariance-dependent current multiplier without another argument.
At the natural kinetic aspect ratio, a pair may already pay the
native logarithmic gap in its heights and leave no positive bracket.
At a given possible first zero, neither the needed threshold nor a
favorable numerical constant is supplied by S17 alone.

There is also a genuine original-history consequence of S7: for two
independent own-cohort paths of the SAME fixed actual q, optional
Dynkin in their product filtration bounds the time integral of its
left side by the sum of their initial heights and source allowances,
divided by delta_src. Conditional versions retain the height at the
honest starting stop; there is no uniform stopped clock unless that
height is itself controlled. This actual-pair statement is separate
from S12/S17, whose validity needs no pair history at all.

The new established resource is the native log-spatial receiving
barrier, integrated on the literal Gaussian or corrected posterior
with exactly paid one-source curvature. Connecting it to the complete
low-gray selected decision/copy current remains the next proof gate.
