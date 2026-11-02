# One common ordinary and receiving posterior trace on the actual selected law

Date: 2026-11-02. Author: /root/physical_response.
Status: complete auxiliary candidate; independent audit requested.
The main argument was communicated before writing and independently
reconstructed by /root/covariance_tests. The unrestricted Holder target
remains open. This note pays a receiving trace and the physical-jump part
of its information source; it does not prove kinetic communication.

## CRP1. Actual law, ordinary posterior, and the new claim

Use one EPM-selected conservative actual kinetic law on [0,T], in any
dimension and 0<sigma<2. Its true Borel feedback row satisfies the original
bounds lambda<=k(t,z,w)<=Lambda and increment evenness. The forward
filtration is usual, retains the initial binary I, and preserves EPM's
conditional-future property at actual stopping times, including honest
independent initial randomization.

Let mu_t=Law(Z_t), and choose a jointly Borel ordinary posterior

 b(t,z)=E[I|Z_t=z] for dt mu_t(dz)-almost every (t,z).

Use actual posterior versions b_0,b_T at the two deterministic endpoints.
BQC gives a forward-adapted PHYSICAL-right cadlag process Bbar taking values
in [0,1], equal to the actual state posterior at every deterministic time.
In particular Bbar_t=b(t,Z_t) for dt dP-almost every (t,omega),
Bbar_0=B_0, and Bbar_T=B_T. Its reverse version Y has the actual terminal
entropy-loss jump retained. Set

 L=E B_0^2-E B_T^2,
 L_Sh=E h2(B_T)-E h2(B_0).

The claim is the existence of ONE Borel gamma:[0,T]xphase->[0,1] such that

 gamma=b                  dt mu_t-almost everywhere;       (CRP1)
 Bbar_tau=gamma(tau,Z_tau) at EVERY actual physical jump;   (CRP2)
 b_C(t,z_post,w)=gamma(t,z_post)    beta-almost everywhere. (CRP3)

Here beta is MSC's sigma-finite marked physical POSTsource measure, and
b_C is its canonical reverse-compensator color. The version gamma is
constructed from actual sampling; it is not an arbitrary extension of b
from ordinary occupation to unsupported receiving states. No universal
right-process family from all phase points is asserted.

## CRP2. A single strict future functional represents Bbar at ALL times

For t<T set ell_n(t)=min(1/n,T-t), and on any cadlag phase path z define

 F_n(t,z)=ell_n(t)^(-1) int_t^(t+ell_n(t)) b(s,z_s)ds.

Let F(t,z) be its limit when the limit exists, zero otherwise. Put
F(T,z)=b_T(z_T). These are bounded Borel time/path functionals. For t<T,
F reads only the strict phase future s>t; the endpoint value at t has no
Lebesgue weight. At T it reads the current terminal phase, which is the
initial state of the stopped future.

The equality b(s,Z_s)=Bbar_s for ds dP implies, by Fubini, that outside
ONE probability-zero set these two bounded functions agree for almost
every s on the ENTIRE interval. On each such path their integrals over
ALL time intervals agree. Right continuity of Bbar consequently gives

 F(t,Z)=Bbar_t for EVERY t<T on that same path.             (CRP4)

Intersect with the probability-one terminal identity at T to include T
as well. This all-time path statement is what permits evaluation at a
singular random clock. A separate deterministic-time almost-sure identity
would not have sufficed.

Since Bbar is forward adapted and cadlag, Bbar_tau is F_tau-measurable
at every actual stopping time tau. Equation CRP4 simultaneously writes
it as the SAME bounded Borel functional of (tau,strict stopped future).
No age-tag posterior or actual postlabel mean is being identified here;
the process in this argument is the bounded binary posterior Bbar.

## CRP3. One finite source covers every nonzero physical mark

Choose the deterministic positive mark weight

 omega0(w)=min(1,|w|^2),     w!=0,
 A_t=sum_(0<s<=t) omega0(Delta V_s).

The original stable upper row gives

 B*=Lambda T int omega0(w)nu(dw)<infinity.

Thus A is an actual adapted increasing pure-jump clock, A_0=0, with
finite second moment and jumps at most one. It includes all physical
marks with strictly positive weight. FWT constructs its canonical
forward-adapted reflected compensator C, C_0=0, with

 beta0(dt,dz)=E[delta_(t,Z_t)dA_t]
             =E[delta_(t,Z_t)dC_t],                   (CRP5)
 E C_T^2<infinity.

If Pi is MSC's compatible reverse marked compensator, then, in reverse
time, dC reflects int omega0(w)Pi(dr,dw). Both A and C have zero mass
at either deterministic endpoint. C may have random atoms, including
atoms where the physical phase is continuous.

Only this ONE positive weight is required. There is no simultaneous
perfection assumption for a family of marked forward birth kernels.

## CRP4. Mix ordinary time, actual source, and canonical clock before selecting

Adjoin to the initial filtration three independent random variables,
independent of the original law: a fair three-way choice J in {0,1,2},
a uniform U in (0,T), and an exponential level E of density exp(-u), u>0.
The terminology fair here means each of the three choices has probability
one third. These variables are all retained in the stopping-time past.

Let tau_A(E) and tau_C(E) be the first respective clock times reaching E,
capped at T, with reached flags R_A=1_(A_T>=E), R_C=1_(C_T>=E). Define
ONE actual stopping rule

 tau=U if J=0; tau=tau_A(E) if J=1; tau=tau_C(E) if J=2.

EPM applies once to this combined rule in the honestly enlarged filtration.
There is an actual state-conditional future kernel K(t,z), defined on this
rule's birth measure, such that bounded stopped future functionals have
conditional expectation K(tau,Z_tau) given F_tau. The kernel does not depend
on J,U,E or any other retained past variable once (tau,Z_tau) is fixed.

Take the common future functional F from CRP2. Since F(tau,Z)=Bbar_tau
is itself F_tau-measurable, conditional expectation gives immediately

 Bbar_tau=K(tau,Z_tau)F=:gamma(tau,Z_tau) almost surely. (CRP6)

A Borel version of the kernel integral defines gamma on the mixed birth
support; extend it by zero elsewhere. It takes values in [0,1].
Equivalently one can condition the product of Bbar_tau with the same
future functional: the conditional variance is zero. The SAME germ and
SAME mixed rule are essential; separately selected kernels would not
by themselves give a common gamma on overlapping source supports.

Restrict CRP6 to J=0 and integrate the uniform time. This gives CRP1.
On J=1 multiply by the integrable reached weight exp(E)R_A and integrate
the independent exponential level. The inverse-level identity gives

 E int |Bbar_t-gamma(t,Z_t)|dA_t=0.                    (CRP7)

The analogous J=2 calculation gives

 E int |Bbar_t-gamma(t,Z_t)|dC_t=0.                    (CRP8)

At a jump the whole level interval is assigned to its true physical
postphase. Capped levels that were not reached have weight zero.
The terminal definition F(T,z)=b_T(z_T) is retained for such capped
stops; it neither inserts a source at T nor erases BQC's possible
terminal information atom. One may explicitly set gamma(0,z)=b_0(z)
and gamma(T,z)=b_T(z): none of the three weighted ordinary/source
measures changes, and the terminal stopped identity remains valid.

Because omega0 is strictly positive at every physical nonzero mark,
CRP7 gives CRP2 outside one probability-zero set, simultaneously for
all actual physical jumps. Countable annular exhaustion is an equivalent
way to make this conclusion explicit.

## CRP5. Canonical marked color loses its apparent mark dependence

Under physical reflection the reverse PREvalue Y_(r-) is Bbar_(T-r).
Equation CRP8 and the marked representation in CRP3 give

 E int omega0(w)|Y_(r-)-gamma(T-r,Z_(T-r))|Pi(dr,dw)=0.

The weight is positive on every nonzero mark, so the equality holds
Pi-almost everywhere without that weight. MSC's predictable projection
of I against Pi therefore gives, for every bounded marked test on a
finite annulus,

 E int I phi(t,Z_t,w)Pi = E int gamma(t,Z_t)phi(t,Z_t,w)Pi.

The expected marked uncolored measure is beta. Thus

 b_C(t,z_post,w)=gamma(t,z_post) beta-almost everywhere. (CRP9)

This is a proved phase-only receiving trace. It is common across all
physical mark annuli and every dominated testing row. Its construction
still specifies only the actual ordinary and receiving supports of this
selected law. It is not a transition rule or a posterior value at arbitrary
unsupported phase points.

## CRP6. The incoming event color is the ordinary prephase value

Since gamma(t,Z_t)=Bbar_t for dt dP, and cadlag processes have only
countably many jumps, the predictable processes satisfy

 gamma(t,Z_(t-))=Bbar_(t-) for dt dP-almost every (t,omega).

Both sides are predictable: gamma is Borel and Z_- is predictable.
The original compensator is absolutely continuous in dt. Therefore
forward compensation on each finite annulus, and then countable exhaustion,
give the equality at EVERY actual physical jump, almost surely. Combining
with CRP2, the actual binary posterior jump is

 Delta Bbar_t=gamma(t,Z_t)-gamma(t,Z_(t-)).             (CRP10)

The event red measure can also be computed directly. The actual state-only
feedback k makes the forward marked source with incoming phase z_pre equal to

 mu_t(dz_pre) k(t,z_pre,w)nu(dw)dt,

and its red part equal to b(t,z_pre) times this measure. Since
z_pre=z_post-(0,w), it follows that

 b_N(t,z_post,w)=gamma(t,z_post-(0,w)) beta-a.e.       (CRP11)

This equality uses forward compensation, not an ordinary posterior value
arbitrarily assigned to a singular receiving state. It also follows from
MSC's Gamma measure, since its reverse postvalue is Bbar_(t-), now identified
at every physical event by the predictable argument above.

## CRP7. Exact physical-jump Dirichlet and KL formulas

Equations CRP9--11 make MSC's conditional Jensen step an EQUALITY on the
physical-jump part. In particular,

 int_0^T int mu_t(dx,dv) int k(t,x,v,w)
       |gamma(t,x,v+w)-gamma(t,x,v)|^2 nu(dw)dt
    =E sum_physical_jumps |Delta Bbar_t|^2 <=L.         (CRP12)

Likewise, with the lower-semicontinuous Bernoulli KL convention,

 int_0^T int mu_t(dx,dv) int k(t,x,v,w)
       KL(gamma(t,x,v)||gamma(t,x,v+w)) nu(dw)dt
    =E sum_physical_jumps KL(Bbar_(t-)||Bbar_t)<=L_Sh.  (CRP13)

The orientation is the physical PREvalue relative to the physical POSTvalue,
which is exactly reverse postvalue relative to reverse prevalue. Infinite
endpoint expressions are excluded on charged positive-mass sectors by the
finite Shannon budget. No reverse orientation is substituted.

There is also an exact phase-measure formula. Let D_phys be BQC's clock
restricted to actual physical jumps and pushed to physical postphase.
For any nonnegative Borel phi,

 int phi dD_phys
  =int dt mu_t(dx,dv) int k(t,x,v,w)
       |gamma(t,x,v+w)-gamma(t,x,v)|^2
       phi(t,x,v+w)nu(dw).

Then D_phys<=D, where D is the full BEM/BQC defect. The analogous formula
holds for the physical-jump part of the Shannon source, with the KL factor
in CRP13. Continuous reverse quadratic variation, nonphysical posterior
jumps and the terminal entropy atom remain as nonnegative residual source.
Neither CRP12 nor CRP13 asserts equality with the TOTAL information loss.

## CRP8. The lower stable floor identifies the receiving velocity measure class

Let m(dt,dx)=dt mu_t^X(dx). Disintegrate ordinary phase occupation as
m(dt,dx) mu_(t,x)(dv). The weighted receiving measure beta0 in CRP5 has
velocity density, relative to m(dt,dx)dv',

 a0(t,x,v')=int mu_(t,x)(dv) k(t,x,v,v'-v)
                  omega0(v'-v)|v'-v|^(-d-sigma).

Its v' integral is between two fixed positive constants, by the original
lower and upper stable bounds. It is finite for Lebesgue-almost every v'.
It is also strictly positive almost everywhere: omega0(w)nu(w)>0 for
w!=0, and a probability mu_(t,x) can be supported at v' alone for at most
one exceptional receiving point. Thus

 beta0 is equivalent to m(dt,dx) times Lebesgue(dv').   (CRP14)

This equivalence legitimizes velocity averages of the receiving trace for
m-almost every (t,x). It is NOT a density theorem for ordinary full-phase
occupation mu, whose conditional velocity law may still be singular. Gamma
is simultaneously defined on the ordinary support and on the equivalent
receiving velocity class by the paid mixed-rule construction.

## CRP9. What is gained and what remains open

The canonical source color now has one legal phase-only representative,
agrees with the ordinary posterior where ordinary occupation is sampled,
and gives exact full-row physical Dirichlet/KL costs bounded by the true
information losses. All marks, dimensions and stable orders are retained.
The original continuous U is unchanged and remains available for NBM/FMC.

This pays an interface previously left implicit in a formal outgoing-weight
entropy identity. It does not identify ordinary and source NOISY posteriors:
convolution under a receiving-source measure may still produce a different
posterior from convolution under ordinary mu. Thus MSC's readout refitting
term need not vanish. No regularity of gamma, positive structural loss L,
full-phase density or normalized two-anchor communication estimate follows
from this trace theorem alone.

Dependencies: EPM2fd20078ff6731c29ad0317dff66f41bcafe94cc;
BQC524284a912dfcebb358b3c0db9a0af5ae3272e8f and SHC953efcd947d914079f3c6a2d50c69839c128d0c3;
FWT222529982efb7fa8a078b84495e20910e331bf1f;
MSC5e68823e63cdee49a64cba532cc6e4f088ea1341. The use of a single mixed
stopping rule and the all-time future-germ passage are proved above.
