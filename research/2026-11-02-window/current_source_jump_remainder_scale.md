# The reverse remainder at any fixed finite jump band has only the linear age scale

Date: 2026-11-02. Author: /root/signed_current.
Status: candidate auxiliary consequence of RBE and EAM; independent
audit requested. It distinguishes the source-event remainder from
the non-source reverse dissipation that could still pay a logarithm.

## JRS1. Fixed source sampling and a uniform entrance-mass moment

Use RBE's actual selected law and the whole ordinary graph. Let beta
be a fixed Borel submeasure of the actual source phase measure on a
buffered strip. It is independent of h. At its events write

 a_h=a_h(t,Z_pre),  g_h=g_h^src(t,Z_post),
 Q=kappa_src(t,Z_post;[0,T]),  m_0=kappa_src(t,Z_post;{0}).

EAM gives

 0<=h g_h=integral exp(-age/h)dkappa_src<=Q,
             h g_h->m_0 in L1(beta).                (JRS1)

In fact Q has every fixed finite beta moment in the present Poisson
and bounded-horizon scope. Fix one rate r_0>0, independently of h.
EAM's proof bounds Q by exp(r_0T) times the fixed-rate temporal germ
of the conditional Laplace count. The fixed-rate reverse formula
has a supremum of every finite moment, by Poisson moments and Doob.
Holder with the finite source count then bounds its summed p-th
power at the actual sources. Thus

                    integral Q^p dbeta<C_p          (JRS2)

for every fixed p<infinity, with constants independent of h.

The incoming source moments satisfy, for every p>1,

 integral a_h dbeta<=C,
 integral a_h^p dbeta<=C_p h^(1-p),
 integral (1+a_h)log(1+a_h)dbeta<=C log(1/h)+C.      (JRS3)

To verify these bounds, first dominate beta by the full actual
source measure. Compensation reduces the incoming expressions to
ordinary time conditional means. Conditional Jensen reduces to
the real Poisson shot-noise tag. Its p-th moment is bounded by
C_p h^(1-p), using T_h^p<=N_T^(p-1)h^(-p)sum exp(-age/h) and
Poisson insertion for the count alone. ASP18--19 give the logarithmic
bound. No independence of the physical future from a source is used.

## JRS2. The incoming-to-posttrace remainder has a precise L1 scale

Set A=1+a_h and G=1+g_h. The exact divergence is

               D_psi(a_h||g_h)=A log A-A log G-A+G.

The first and third terms, after multiplying by h and integrating,
tend to zero by JRS3. For the logarithm involving the posttrace use

       log G<=log(1+1/h)+log(1+Q).

The first part gives O(h log(1/h)) after multiplication by h A.
For the second part Holder, JRS2 and JRS3 give for any fixed p>1

 h integral A log(1+Q)dbeta
                  <=C_p[h+h^(1/p)] ->0.             (JRS4)

These estimates are absolute. In particular

 integral |h D_psi(a_h||g_h)-h g_h|dbeta ->0.

Combining with JRS1 proves the stronger L1 assertion

               h D_psi(a_h||g_h)->m_0
                                      in L1(beta). (JRS5)

Thus the actual source-event reverse convex remainder is O(1/h).
It cannot itself supply a positive multiple of log(1/h)/h. This
does not contradict EAM's possibly divergent h D_psi(a_h+1/h||g_h):
that is a DIFFERENT Bregman divergence, with its first argument
shifted by the actual birth increment.

## JRS3. Whole-graph escape also makes the incoming logarithm vanish

For the full ASP tag, whole-graph escape holds on every compact base
carrier where the graph function is continuous. Such carriers exhaust
the finite old time--base measure by Lusin and ordinary compact
exhaustion. Given epsilon>0 choose one with old complement mass below
epsilon. ASP escape says the recent base mass of that carrier tends
to zero. Since N_h=a_h M,

 M({a_h>delta})<=epsilon+delta^(-1)N_h(carrier).

First let h decrease, then epsilon decrease. Therefore a_h->0 in
measure for the ONE old time--base measure. Its first moments stay
bounded. The sublinear function log(1+r) is consequently uniformly
integrable and

             integral log(1+a_h)dM ->0.             (JRS6)

The incoming source compensator, and domination for any fixed source
submeasure, give the same vanishing for the incoming source logarithm.
This argument uses the WHOLE graph and the family of carrier escape
statements. A single positive-mass carrier would not suffice.

## JRS4. The exact scaled current now isolates the remaining payment

On the full source strip, RBE10, JRS5 and JRS6 give, with the two
entropy faces retained through RBE's interval convention,

 h C_h^psi(I)+h E R_psi,non(I)
       =integral log(1+g_h^src) d beta_src^I
                   -integral m_0 d beta_src^I+o(1). (JRS7)

This is an asymptotic identity, not a bound on either side separately.
The source-atom term is finite and independent of h. Hence the only
possible unbounded part at the scaled current level is the source
logarithm, balanced against the NONsource reverse convex dissipation.

In particular, if that logarithm diverges, a uniform O(1/h) current
bound requires a corresponding divergence in h E R_non. The bare
source-event convex remainder cannot provide it. Eliminating m_0
alone likewise does not bound the source logarithm.

## JRS5. The same limitation holds on every fixed finite physical jump band

The argument extends to any fixed physical jump category bounded
away from zero, with bounded predictable intensity and the same
finite source-Palm moments. Apply SRG to its stopping rules and EAM
to the same original A-age labels along its postjump germs. The
incoming estimate JRS3 follows from bounded-intensity compensation;
the fixed-rate germ moment uses the category count moments. Therefore

 h E sum_(jumps in fixed band) D_psi(A_h(t-)||A_h(t+))
             -> integral m_0^(band) d beta_band<infinity. (JRS8)

This uses no equality of the band count and the original A-source
count. The entrance age kernel always refers to the original label.
The true whole-graph incoming trace is paid by predictable compensation,
and the posttrace by the common phase germ.

Consequently no finite collection of FIXED annuli can by itself
cancel a source logarithm of order log(1/h)/h. The remaining candidate
payment must involve progressively smaller physical jump scales,
the continuous reverse martingale dissipation, or reverse information
jumps not exhausted by those fixed physical bands. Constants in
JRS8 are not uniform as the band approaches zero; interchanging that
exhaustion with h down to zero is precisely not justified here.

Dependencies: RBE5007e48bfa7d942b4b23831442a2ebb1693fe592, EAM's
coherent entrance-age kernel, SRG, ASP's actual count moments and
whole-source carrier escape. All limits are taken at fixed actual
law and fixed source/jump-band restriction.
