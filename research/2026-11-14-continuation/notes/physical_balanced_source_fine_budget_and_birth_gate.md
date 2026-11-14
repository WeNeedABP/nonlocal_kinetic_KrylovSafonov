# Fine budgets for physical balanced sources: a local bootstrap and the exact gate

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **PBF**, version 1.
Status: proved conditional source-budget interfaces and exact birth
classifier tradeoff. No global feedback closure or target result.

The new source considered here is an ACTUAL physical source followed
by the unchanged q continuation. It is not BCF's fixed-output Doob
population. On a short relative logarithmic band its fine risk is
bounded by the original band's fine risk, with no loss in alpha.
On a long band, the required extra estimate is an explicit future
bad-level potential. A birth cutoff using the current prereward H_i
does not establish that estimate. Moreover a balanced focal birth
cannot retain both colors while enforcing a sufficiently small
sharp-decoder error, except through its displayed displacement tail.

## 1. Conditional physical-source setup

Fix an original horizon T, tau=T-t, and z=log(tau_*/tau). Let the
original first-source strip have ended before the fine strip in use.
The same conservative original q law propagates all physical particles.
Its native ground g obeys |L_qg|<=C_g g, so

    P^q_(s,t)g<=exp(C_g(t-s))g.                       (PBF1)

Let M^0_t be the original population. On a fixed finite positive
prefix, suppose an actual augmented population has the exact Duhamel
representation

    M^A_(T,t)=M^0_t+int_(t_L)^t B_(T,s)P^q_(s,t)ds,   (PBF2)

where the immutable bit is retained and t_L=T-tau_*exp(-L). This
note is conditional on that source realization and its stated current;
it does not construct an output-conditioned path law by assumption.

Use one common observation kernel whose integrated mass at a parent
(x,v) is at most C_o g(v). The centered reference kernel proposed by
/root has this property:

    C_a(y)=K_a(y)k(y)/z,  a=A tau,
    F=X+tau(V+Y),       dN=g(V)C_a(Y)dM dy,
    m_a=int C_a(y)dy<=C_o.                            (PBF3)

Here k is positive, even, and rapidly decreasing. A fixed positive
Gaussian floor may be included when the source construction retains
its exact latent convention. The balanced raw-focal algebra in Section
4 is stated explicitly at zero Gaussian floor, as in the proposed
source formula; no unrecorded resampling of that latent is made.

Write R^A_T(z) and R^0_T(z) for the corresponding homogeneous binary
Brier risks. Suppose the source has the exact weighted birth mass

    sum_i int g(w)B_(T,s)(dx,dw,di)
            =2 beta_T(s)R^A_T(z_s),
    beta_T(s)=C_b/[(T-s)z_s].                         (PBF4)

All constants below are uniform in the fixed finite prefix. Source
position preservation is useful in Section 4, but PBF1--2 alone are
enough for the following mass calculation.

## 2. A genuine fine-budget bootstrap on a short relative z-band

The Brier perspective has nonnegative partial derivatives at most one.
Consequently adding any positive colored observation measure increases
risk by at most that measure's total mass. PBF1--4 therefore give

    R^A_T(z)<=R^0_T(z)+K int_L^z R^A_T(s)ds/s,
    K=2C_b C_o exp(C_g H).                            (PBF5)

This estimates the actual mass of physical descendants. BCF3--4's
fixed-output multiplier is not substituted for that mass.

For L<=z<=M=(1+epsilon)L, Tonelli gives

    int_L^M R^A_T(z)dz
      <=int_L^M R^0_T(z)dz
             +K int_L^M [(M-s)/s]R^A_T(s)ds
      <=int_L^M R^0_T(z)dz+K epsilon int_L^M R^A_T(z)dz.

Thus, if epsilon<=1/(2K),

    int_L^M int_T R^A_T(z)dT dz
                    <=2 int_L^M int_T R^0_T(z)dT dz.  (PBF6)

There is no division by alpha, no H_i source trace, and no new decoder
modulus in this estimate. It is a useful local consequence of the
proposed PHYSICAL realization. In particular the native LFB constant
is inherited on each such band when its augmentation is started there.

The new weighted source mass on that band is also bounded by

    int_T int_(t_L)^(t_M) int g dB ds
           <=(4C_b/L) int_L^M int_T R^0_T(z)dT dz.    (PBF7)

This does not glue independent bands without a price. At the right
endpoint the discarded children may have risk at most K/L times the
band's original fine integral. Multiplication by the critical endpoint
weight M makes the restart face O(K M/L) times that integral. Summing
over bands is only O(the original fine budget), not a native-vanishing
error. Keeping the children instead returns the full Volterra kernel
in PBF5, whose unweighted global norm grows with M/L. This is exactly
where a further actual signed or fidelity estimate is needed.

## 3. Exact long-band bad-level potential and a sufficient gate

Let theta_alpha(t,x) be the ORIGINAL sharp spatial decoder, with its
native modulus and threshold b alpha z from LFB. Write

    E_i(t,x)=|theta_alpha(t,x)-i|.

For a child born at (s,x,v,i), define the exact weighted future potential

    K_(T,alpha,M)(s,x,v,i)
      =g(v)^(-1) E^q_(s,x,v)
          int_s^(T-tau_*exp(-M))
              g(V_t) 1_{E_i(t,X_t)>b alpha z_T(t)}
                                      dt/(T-t).       (PBF8)

The natural-law version has the exact positive Feynman--Kac multiplier
exp(int_s^t (L_qg/g)(r,Z_r)dr). It is bounded above and below by
fixed structural constants on the physical horizon. It is not silently
removed when identifying PBF8. At a fixed prefix, K is a finite
nonnegative Borel future value.

The classifier proof, the ACTUAL Duhamel formula, and positive Tonelli
show that the new bad-parent part of the integrated fine budget is at
most a fixed constant times

    int_T int_s sum_i int g(v) K_(T,alpha,M)(s,x,v,i)
                                             dB_(T,s) ds. (PBF9)

The displacement part of the classifier proof remains separate. It
must be bounded for the new population using its actual observation
and moments; bounded birth mass alone does not silently provide that
bound for a horizon-dependent population.

A sufficient predictable birth gate for the BAD-PARENT part is

    K_(T,alpha,M)(s,x,v,i)<=eta z_s                    (PBF10)

on every accepted birth. Combining PBF4 and PBF10 bounds PBF9 by

    2C_b eta int_L^M int_T R^A_T(z)dT dz.              (PBF11)

For sufficiently small eta this term is absorbable in a fine-budget
estimate. The prefix M is fixed before the native passage, so a gate
defined from this deterministic future value is a present-state
selection, not conditioning on the realized future path.

PBF10 is a sufficient NEW obligation, not an established property of
the proposed source. If acceptance deletes some births, its lost
signed source gain must be retained in the current. It is invalid to
combine the gated fine budget with the ungated cubic gain.

One can preserve exact focal color balance while making a cost-aware
gate. Disintegrate the two equal focal birth measures over f and let
kappa_i(f) be their respective conditional means of PBF8. A COMMON
factor chi(f) between zero and one preserves that balance. Choosing

    chi(f)=min(1,2eta z_s/[kappa_0(f)+kappa_1(f)])       (PBF12)

with the zero-denominator convention one bounds the accepted potential
cost by 2eta z_s times the UNGATED one-color focal birth mass. The
rejected focal mass is still explicit and unpaid. No claim is made
that it is small.

## 4. Exact balanced birth versus the sharp decoder

At a fixed (T,t), let p_i(f) be PBF3's current colored output densities,
u=p_1/(p_0+p_1), r_0=u, r_1=1-u, and a(f)=p_0p_1/(p_0+p_1). The
proposed physical source, before any extra gate, is

    B_i(dx,dw)=beta int M_i(dx,dv)
              [g(v)/g(w)] C_a(w-v) r_i(x+tau w)dw.    (PBF13)

It keeps the original source position x and bit. Its g-weighted RAW
FOCAL output f=x+tau w has density

    beta r_i(f)p_i(f)=beta a(f),  i=0,1.              (PBF14)

Thus every deterministic classifier c(f) in {0,1} makes exactly
beta R mistakes on that raw focal birth. A fresh common reference
convolution preserves the equality of the two color densities, with
the corresponding m_a factor. These are elementary source identities;
they do not identify a new conservative physical transition.

Take the ORIGINAL LFB nearer-level classifier at threshold b alpha z.
Let d_z be one third of the separation between its two spatial level
sets; d_z>=c exp(-z/4) on the stipulated native fine range. Its
correctness on good incoming points gives the exact inequality

    beta R
      <=sum_i int g(w)1_{E_i(t,x)>b alpha z}dB_i(dx,dw)
          +sum_i int g(w)1_{tau |w|>d_z}dB_i(dx,dw).  (PBF15)

Empty level sets are handled by the same bad-parent term as in LFB.
Every large velocity is retained in the second term. Consequently,
if a COMMON accepted-source construction remains balanced and enforces
E_i(t,x)<=eta alpha z with eta<b at every accepted birth, its entire
one-color balanced mass is bounded by that actual displacement tail.
A small-decoder-error gate cannot simultaneously keep the unrestricted
balanced gain on ordinary bounded velocities. This is an exact native
classifier tradeoff, not a frozen-prior counterexample.

In particular, the current prereward H_i cannot simply be substituted
for E_i in PBF15: it is a value for a LATER fixed reward and is not a
pointwise upper bound for the sharp decoder at the present time.

## 5. Even a stronger supermartingale majorant leaves a logarithm

For clarity, temporarily suppose a stronger nonnegative excessive
field H_i DOES dominate E_i along every descendant. This premise is
not asserted for the present NGB envelopes. Conditional Markov and
PBF8 then give, up to the bounded ground-potential factor,

    K_(T,alpha,M)(s,z,i)
        <=[C H_i(s,z)/(b alpha)] log(M/z_s).           (PBF16)

Thus a birth cutoff H_i<=eta alpha z_s leaves the factor
log(M/z_s). A logarithmically tightened cutoff

    H_i<=eta alpha z_s/[1+log(M/z_s)]                 (PBF17)

would imply PBF10 under this stronger majorant premise, with its
structural constants. Its rejected source gain and the displacement
term would still need their own estimates.

The logarithm cannot be removed using only bounded nonnegative
supermartingale information. Here is a precise scalar calibration,
NOT a kinetic law or a target counterexample. On log-time [l,M],
start from h=eta alpha l with eta<2b. At a time l'>l close to l,
make a fair jump to 2b alpha l' with probability h/(2b alpha l')
and to zero otherwise. While alive thereafter set H_z=2b alpha z
and kill it to zero with hazard dz/z. Its deterministic positive
drift is exactly canceled by the expected downward jump, so this
is a bounded nonnegative martingale for 2b alpha M<=1. It obeys

    P(H_z>b alpha z)=h/(2b alpha z),  z>=l',

and hence its expected bad-level integral equals

    [h/(2b alpha)] log(M/l').                         (PBF18)

The pathwise birth cutoff H_l=h<=eta alpha l is satisfied. Taking
l' down to l proves the sharp logarithmic loss in this class. No
source-age rearrangement alone removes it.

## 6. Exact remaining requirement

The physical realization supplies the useful local result PBF6, which
BCF's mass-only warning does not exclude. A global native fine budget
still requires a bound such as PBF9--11 with the actual decoder,
or an equivalent signed control of the rejected/restarted faces.
The current H_i source estimate, its time-integrated coefficient
beta/z, and bounded total mass do not establish that bound.

In particular beta/z=C_b/[(T-s)z_s^2] is integrable in physical time
at a fixed horizon, but it is not a bounded multiplier of an arbitrary
native curvature-work density. Concentration of that density near a
fine time is not ruled out by its unweighted work budget. This is the
precise distinction between the proposed receiving-value convolution
estimate and a completed native fine-budget bootstrap.

Exact inputs: LFB v2 `c70dd6a3dca90da8b3718f11048982872a779bbe`, read
in full; BCF `80a67b048a902066f9b93f709791dbce9afd14cf`, read in full;
IRA `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`; and the original
native ground identity in NLA v2 `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
The centered-k source formula PBF13 was proposed and independently
derived by /root; this note records only its conditional fine-budget
consequences and independently checks PBF14--15. Its full current and
existence are owned by the separate source-construction note.
